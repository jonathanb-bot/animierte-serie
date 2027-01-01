"""Prüft jede gesprochene Zeile gegen den Text und misst die Wortzeiten.

python ton/stimme_pruefen.py <ordner mit NNN.wav / NNN_sNN.wav> [nummern]     WHISPER=<Ordner des Modells>

Schreibt <ordner>/urteil.json (Ähnlichkeit, Tempo, Tonhöhe je Aufnahme). Mit --uebernehmen kommt pro Zeile die beste Aufnahme als
ton/stimme/NNN.flac ins Projekt und alle Zeiten nach ton/zeiten.json. Die Aufnahmen selbst werden nicht verändert.
"""
import difflib, glob, json, os, re, sys, time
import numpy as np, soundfile as sf
from math import gcd
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
from drehtext import T

ZAHL = {'1': 'eins', '2': 'zwei', '3': 'drei', '4': 'vier', '5': 'fünf', '6': 'sechs', '7': 'sieben', '8': 'acht', '9': 'neun', '10': 'zehn', '11': 'elf', '12': 'zwölf', '31': 'einunddreißig', '147': 'hundertsiebenundvierzig', '4000': 'viertausend', '100': 'hundert', '600': 'sechshundert', '16': 'sechzehn', '3000': 'dreitausend', '10000': 'zehntausend', '16en': 'sechzehnten', '12': 'zwölf', '20': 'zwanzig', '13': 'dreizehn', '30': 'dreißig', '1000': 'tausend', '2000': 'zweitausend'}


def norm(w):
    w = re.sub(r'[^0-9a-zäöüß]', '', w.lower()); return ZAHL.get(w, w).replace('ß', 'ss')


def zahlen(g):
    """Whisper trennt „4.000“ in „4“ und „.000“: wieder zusammensetzen."""
    out = []
    for w, a, b in g:
        if out and re.match(r'^\.\d{3}\D*$', w) and out[-1][0].isdigit(): out[-1] = (out[-1][0] + w, out[-1][1], b)
        else: out.append((w, a, b))
    return out


def lade16(p):
    from scipy.signal import resample_poly
    a, sr = sf.read(p, dtype='float32'); a = a if a.ndim == 1 else a.mean(1); g = gcd(sr, 16000); return resample_poly(a, 16000 // g, sr // g).astype('float32'), a, sr


def tonhoehe(a, sr):
    """Median der Grundfrequenz über Autokorrelation (nur zum Vergleichen, es wird nichts verändert)."""
    n, out = int(.04 * sr), []
    for i in range(0, len(a) - n, n // 2):
        x = a[i:i + n] - a[i:i + n].mean()
        if np.sqrt((x * x).mean()) < .02: continue
        r = np.correlate(x, x, 'full')[n - 1:]; lo, hi = int(sr / 320), int(sr / 70); k = lo + int(np.argmax(r[lo:hi]))
        if r[k] > .45 * r[0]: out.append(sr / k)
    return float(np.median(out)) if out else 0.


def wortzeiten(text, gehoert, dauer):
    """Ordnet gehörte Wörter (Text, Beginn, Ende) den Wörtern des Drehtexts zu und füllt Lücken nach Wortlänge auf."""
    soll = text.split(); a, b = [norm(w) for w in soll], [norm(w) for w, _, _ in gehoert]; t = [None] * len(soll)
    for art, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if art == 'equal':
            for i, j in zip(range(i1, i2), range(j1, j2)): t[i] = gehoert[j][1]
        elif art == 'replace' and i2 > i1:
            von, bis = gehoert[j1][1], gehoert[j2 - 1][2]; g = [len(x) + 1 for x in a[i1:i2]]; s = 0
            for k, i in enumerate(range(i1, i2)): t[i] = von + (bis - von) * s / sum(g); s += g[k]
    t[0] = 0. if t[0] is None else min(t[0], .12); i = 0
    while i < len(t):
        if t[i] is None:
            j = i
            while j < len(t) and t[j] is None: j += 1
            bis = t[j] if j < len(t) else dauer; g = [len(x) + 2 for x in a[i - 1:j]]; s = 0; von = t[i - 1]
            for k in range(i, j): s += g[k - i]; t[k] = von + (bis - von) * s / sum(g)
            i = j
        i += 1
    for i in range(1, len(t)): t[i] = max(t[i], t[i - 1] + .03)
    return [round(float(x), 3) for x in t]


def satzanfaenge(text, worte):
    """Beginn jedes Teilsatzes, gleich geteilt wie in zeitplan.satzzeiten."""
    teile = [x for x in re.split(r'(?<=[.?!:])[“"]?\s+', text) if x.strip()]; n, out = 0, []
    for x in teile: out.append(0. if not out else worte[min(n, len(worte) - 1)]); n += len(x.split())
    return out


def kanten(a, sr, worte, text):
    """Legt den Beginn eines Teilsatzes genau auf das Ende der Pause davor."""
    n = int(.01 * sr); e = np.sqrt(np.convolve(a * a, np.ones(n) / n, 'same')); leise = e < max(.008, e.max() * .035); w = list(worte); soll = text.split()
    for i in range(1, len(w)):
        if soll[i - 1].rstrip('“"')[-1:] not in '.?!:,': continue
        m = int(w[i] * sr); von, bis = max(0, m - int(.35 * sr)), min(len(a), m + int(.35 * sr)); x = leise[von:bis]
        if not x.any(): continue
        d = np.flatnonzero(np.diff(np.concatenate(([0], x.astype(np.int8), [0])))).reshape(-1, 2); d = d[(d[:, 1] - d[:, 0]) > .05 * sr]
        if len(d): k = d[np.argmin(abs(d[:, 1] + von - m))]; w[i] = round(float((k[1] + von) / sr), 3)
    return w


def huelle(a, sr, bezug, rate=24):
    """Lautstärke der Stimme, 24 Werte pro Sekunde, 0..1 auf die Figur normiert (bewegt den Mund)."""
    k = int(np.ceil(len(a) / sr * rate)); e = np.array([np.sqrt((a[int(i * sr / rate):max(int(i * sr / rate) + 1, int((i + 1) * sr / rate))] ** 2).mean()) for i in range(k)]); return [round(float(x), 2) for x in np.clip(e / bezug, 0, 1) ** .7]


# Was die Lautschrift oder die Spracherkennung anders schreibt als der Drehtext
GLEICH = [('ranges sss', 'ranges s'), ('essessess', 's'), ('sss', 's'), ('ssrang', 'srang'), ('essrang', 'srang'), ('effrang', 'frang'), ('f rang', 'frang'), ('s rang', 'srang'), ('rang eff', 'rang f'), ('rang ess', 'rang s'), ('dandschen', 'dungeon'), ('danschen', 'dungeon'), ('dangen', 'dungeon'), ('kaël', 'kael'), ('kaell', 'kael'), ('marcht', 'macht'), ('sechzehn geburtstag', 'sechzehnten geburtstag'), ('nr sieben', 'nummer sieben'), ('ss rang', 'srang'), ('essrank', 'srang'), ('ssrang', 'srang')]


def vergleich(t):
    t = re.sub(r'\b([A-Za-zÄÖÜäöü])-(?=\1)', '', t); t = ' '.join(norm(w) for w in t.replace('…', ' ').split())
    t = re.sub(r'\bk l\b', 'kl', t); t = re.sub(r'\b(kl|ka el|kah el|kahel|kaehl)\b', 'kael', t)
    for a, b in GLEICH: t = t.replace(a, b)
    return t.replace(' ', '')


# Umgebung: welche Sprache und welcher Sprecher steckt in einer Aufnahme (Abstand zur Grundprobe der Figur)
def stimmabdruck(a, sr):
    """Klangfarbe als Mittel und Streuung von 20 Mel-Cepstrum-Werten der stimmhaften Teile, unabhängig vom Text."""
    from scipy.fft import dct
    n, h = int(.025 * sr), int(.01 * sr); i = np.arange(0, len(a) - n, h); X = np.abs(np.fft.rfft(a[i[:, None] + np.arange(n)] * np.hanning(n), 1024)) ** 2; f = np.fft.rfftfreq(1024, 1 / sr); mel = lambda x: 2595 * np.log10(1 + x / 700); k = np.linspace(mel(80), mel(8000), 34); F = np.maximum(0, 1 - abs(mel(f)[None] - k[1:-1, None]) / (k[1] - k[0])); e = X.sum(1); X = X[e > np.percentile(e, 45)]; C = dct(np.log(X @ F.T + 1e-9), axis=1, norm='ortho')[:, 1:20]; return C.mean(0)


if __name__ == '__main__':
    arg = [x for x in sys.argv[1:] if not x.startswith('--')]; ordner = arg[0]; nur = None
    if len(arg) > 1: nur = {n for x in arg[1].split(',') for n in range(int(x.split('-')[0]), int(x.split('-')[-1]) + 1)}
    pu = os.path.join(ordner, 'urteil.json'); U = json.load(open(pu)) if os.path.exists(pu) else {}
    offen = [p for p in sorted(glob.glob(os.path.join(ordner, '[0-9][0-9][0-9]_s*.wav'))) if '.teil' not in p and os.path.basename(p)[:-4] not in U and (nur is None or int(os.path.basename(p)[:3]) in nur)]
    if offen:
        from faster_whisper import WhisperModel
        from concurrent.futures import ThreadPoolExecutor
        k = int(os.environ.get('KERNE', 4)); m = WhisperModel(os.environ['WHISPER'], device='cpu', compute_type='int8', cpu_threads=1, num_workers=k)
        def eins(p):
            name = os.path.basename(p)[:-4]; nr = int(name[:3]); text = T[nr][0]; x, a, sr = lade16(p); seg, _ = m.transcribe(np.concatenate([np.zeros(3200, np.float32), x, np.zeros(4800, np.float32)]), language='de', word_timestamps=True, beam_size=5, condition_on_previous_text=False)
            g = zahlen([(w.word.strip(), max(0., w.start - .2), max(0., w.end - .2)) for s in seg for w in s.words]); d = len(a) / sr; soll, ist = vergleich(text), vergleich(' '.join(w for w, _, _ in g)); q = difflib.SequenceMatcher(None, soll, ist, autojunk=False).ratio() if ist else 0.
            w = kanten(a, sr, wortzeiten(text, g, d), text) if g else None; pausen = [b_ - a_ for (_, _, a_), (_, b_, _) in zip(g, g[1:])]; e = np.sqrt(np.convolve(a * a, np.ones(480) / 480, 'same'))[::240]
            return name, dict(nr=nr, wer=T[nr][2], dauer=round(d, 3), gleich=round(q, 3), tempo=round(len(soll) / d, 1), hoehe=round(tonhoehe(a, sr)), pause=round(max(pausen, default=0), 2), spitze=round(float(abs(a).max()), 3), laut=round(float(20 * np.log10(np.sqrt((a * a).mean()) + 1e-9)), 1), grund=round(float(20 * np.log10(np.percentile(e, 3) + 1e-6)), 1), farbe=[round(float(v), 2) for v in stimmabdruck(a, sr)], gehoert=' '.join(w_ for w_, _, _ in g), worte=w, saetze=satzanfaenge(text, w) if w else [0.])
        with ThreadPoolExecutor(k) as ex:
            for i, (name, u) in enumerate(ex.map(eins, offen)):
                U[name] = u
                if i % 8 == 7 or i == len(offen) - 1: json.dump(U, open(pu + '.neu', 'w'), ensure_ascii=False, indent=0); os.replace(pu + '.neu', pu)
    from besetzung import R
    W = {}                                       # Mitte jeder Figur, getrennt nach ruhigen und starken Zeilen
    for w in {(u['wer'], R.get(u['nr'], 'ruhig')) for u in U.values()}:
        x = [u for u in U.values() if (u['wer'], R.get(u['nr'], 'ruhig')) == w and u['gleich'] > .8] or [u for u in U.values() if (u['wer'], R.get(u['nr'], 'ruhig')) == w]; W[w] = dict(tempo=np.median([u['tempo'] for u in x]), hoehe=np.median([u['hoehe'] for u in x]), laut=np.median([u['laut'] for u in x]), farbe=np.median([u['farbe'] for u in x], 0))
    for w, h in {('malzar', 'laut'): 125, ('malzar', 'zorn'): 125, ('kael', 'ruhig'): 130}.items():
        if w in W: W[w]['hoehe'] = h              # feste Zielhöhe, damit die Figur in jeder Zeile derselbe Mensch bleibt
    def strafe(u):
        m_ = W[u['wer'], R.get(u['nr'], 'ruhig')]; f = np.sqrt(((np.array(u['farbe']) - m_['farbe']) ** 2).mean())
        return (1 - u['gleich']) * 10 + max(0, abs(u['tempo'] / m_['tempo'] - 1) - .3) * 1.5 + max(0, u['tempo'] - 16.5) * .12 + max(0, abs(np.log2(max(50, u['hoehe']) / max(50, m_['hoehe']))) - .2) * 3 + max(0, abs(u['laut'] - m_['laut']) - 3) * .12 + max(0, u['pause'] - 1.0) + .06 * f + max(0, u['grund'] + 50) * .03 + (3 if u['spitze'] > .995 else 0) + max(0, -27 - u['laut']) * .1 + max(0, u['spitze'] - .72) * 5
    beste = {}
    for k, u in U.items():
        if u['nr'] not in beste or strafe(u) < strafe(U[beste[u['nr']]]): beste[u['nr']] = k
    fest = os.path.join(H, 'ton', 'zeiten.json')          # Zeiten sind eingefroren: andere Aufnahme nur, wenn sie hörbar besser und praktisch gleich lang ist
    if '--fest' in sys.argv and os.path.exists(fest):
        alt = json.load(open(fest))
        for n in list(beste):
            a = alt[str(n)]; x = [k for k, u in U.items() if u['nr'] == n and abs(u['dauer'] - a['dauer']) <= .15]; b = min(x, key=lambda k: strafe(U[k])); beste[n] = b if strafe(U[b]) < strafe(U[a['aufnahme']]) - .1 else a['aufnahme']
    wahl = os.path.join(H, 'ton', 'wahl.json')          # von Hand festgelegte Aufnahmen {nr: Saat}
    if os.path.exists(wahl): beste.update({int(n): '%03d_s%d' % (int(n), s) for n, s in json.load(open(wahl)).items() if '%03d_s%d' % (int(n), s) in U})
    sprech = [n for n in T if T[n][0]]
    for w in sorted(W): print('%-22s %5.1f Z/s %4.0f Hz %6.1f dB' % ('/'.join(w), W[w]['tempo'], W[w]['hoehe'], W[w]['laut']))
    print('Aufnahmen %d, Zeilen %d von %d, Sprechzeit %.1f s' % (len(U), len(beste), len(sprech), sum(U[k]['dauer'] for k in beste.values())))
    alle = '--alle' in sys.argv
    for n in sorted(beste):
        u = U[beste[n]]; x = strafe(u)
        if alle or x > .6 or u['gleich'] < .97: print('%s%s %-10s %.2f  gleich %.3f  %.1f s  %.1f Z/s  %d Hz  %.1f dB  Grund %.0f  Pause %.2f  | %s' % ('<< ' if u['gleich'] < .97 else '   ', beste[n], u['wer'], x, u['gleich'], u['dauer'], u['tempo'], u['hoehe'], u['laut'], u['grund'], u['pause'], u['gehoert'][:110]))
    if '--uebernehmen' in sys.argv:
        ziel = os.path.join(H, 'ton', 'stimme'); os.makedirs(ziel, exist_ok=True); Z = {}; ton = {n: sf.read(os.path.join(ordner, k + '.wav'), dtype='float32') for n, k in beste.items()}; bezug = {}
        for w in {T[n][2] for n in beste}:
            e = np.concatenate([np.sqrt((a[:len(a) // 1000 * 1000].reshape(-1, 1000) ** 2).mean(1)) for n, (a, sr) in ton.items() if T[n][2] == w]); bezug[w] = float(np.percentile(e, 96)) + 1e-9
        for n in sprech:
            if n not in beste: continue
            k = beste[n]; a, sr = ton[n]; sf.write(os.path.join(ziel, '%03d.flac' % n), a, sr, subtype='PCM_24'); Z[str(n)] = dict(dauer=U[k]['dauer'], saetze=U[k]['saetze'], worte=U[k]['worte'], huelle=huelle(a, sr, bezug[T[n][2]]), aufnahme=k)
        open(os.path.join(H, 'ton', 'zeiten.json'), 'w').write('{\n' + ',\n'.join('"%s": %s' % (n, json.dumps(z)) for n, z in Z.items()) + '\n}\n'); print('übernommen:', len(Z), 'Zeilen')
