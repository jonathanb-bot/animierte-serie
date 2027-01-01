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

ZAHL = {'1': 'eins', '2': 'zwei', '3': 'drei', '4': 'vier', '5': 'fünf', '6': 'sechs', '7': 'sieben', '8': 'acht', '9': 'neun', '10': 'zehn', '11': 'elf', '12': 'zwölf', '31': 'einunddreißig', '147': 'hundertsiebenundvierzig', '4000': 'viertausend', '100': 'hundert', '600': 'sechshundert', '20': 'zwanzig', '13': 'dreizehn', '30': 'dreißig', '1000': 'tausend', '2000': 'zweitausend'}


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


if __name__ == '__main__':
    arg = [x for x in sys.argv[1:] if not x.startswith('--')]; ordner = arg[0]; nur = None
    if len(arg) > 1: nur = {n for x in arg[1].split(',') for n in range(int(x.split('-')[0]), int(x.split('-')[-1]) + 1)}
    pu = os.path.join(ordner, 'urteil.json'); U = json.load(open(pu)) if os.path.exists(pu) else {}
    offen = [p for p in sorted(glob.glob(os.path.join(ordner, '[0-9][0-9][0-9]*.wav'))) if '.teil' not in p and os.path.basename(p)[:-4] not in U and (nur is None or int(os.path.basename(p)[:3]) in nur)]
    if offen:
        from faster_whisper import WhisperModel
        m = WhisperModel(os.environ['WHISPER'], device='cpu', compute_type='int8', cpu_threads=int(os.environ.get('KERNE', 4)))
        for p in offen:
            name = os.path.basename(p)[:-4]; nr = int(name[:3]); text = T[nr][0]; x, a, sr = lade16(p); seg, _ = m.transcribe(np.concatenate([np.zeros(3200, np.float32), x, np.zeros(4800, np.float32)]), language='de', word_timestamps=True, beam_size=5, condition_on_previous_text=False)
            g = zahlen([(w.word.strip(), max(0., w.start - .2), max(0., w.end - .2)) for s in seg for w in s.words]); d = len(a) / sr; soll = ''.join(norm(w) for w in text.split()); ist = ''.join(norm(w) for w, _, _ in g); q = difflib.SequenceMatcher(None, soll, ist, autojunk=False).ratio() if ist else 0.
            w = kanten(a, sr, wortzeiten(text, g, d), text) if g else None; pausen = [b_ - a_ for (_, _, a_), (_, b_, _) in zip(g, g[1:])]
            U[name] = dict(nr=nr, dauer=round(d, 3), gleich=round(q, 3), tempo=round(len(soll) / d, 1), hoehe=round(tonhoehe(a, sr)), pause=round(max(pausen, default=0), 2), spitze=round(float(abs(a).max()), 3), laut=round(float(20 * np.log10(np.sqrt((a * a).mean()) + 1e-9)), 1), gehoert=' '.join(w_ for w_, _, _ in g), worte=w, saetze=satzanfaenge(text, w) if w else [0.])
            json.dump(U, open(pu, 'w'), ensure_ascii=False, indent=0)
            print('%s  %.3f  %.1f Z/s  %d Hz  %.1f dB  Pause %.2f  %s' % (name, q, U[name]['tempo'], U[name]['hoehe'], U[name]['laut'], U[name]['pause'], '' if q > .97 else '<< ' + U[name]['gehoert'][:110]), flush=True)
    med = np.median([u['tempo'] for u in U.values()]); mh = np.median([u['hoehe'] for u in U.values() if u['hoehe']]); ml = np.median([u['laut'] for u in U.values()])
    strafe = lambda u: (1 - u['gleich']) * 10 + max(0, abs(u['tempo'] / med - 1) - .22) * 3 + max(0, abs(np.log2(max(50, u['hoehe']) / mh)) - .25) * 4 + max(0, abs(u['laut'] - ml) - 3) * .15 + max(0, u['pause'] - 1.0)
    beste = {}
    for k, u in U.items():
        if u['nr'] not in beste or strafe(u) < strafe(U[beste[u['nr']]]): beste[u['nr']] = k
    schlecht = sorted(n for n, k in beste.items() if strafe(U[k]) > .35); print('Mitte: %.1f Z/s, %.0f Hz, %.1f dB. Aufnahmen %d, Zeilen %d von %d' % (med, mh, ml, len(U), len(beste), len(T)))
    print('Noch nicht gut:', ','.join(map(str, schlecht)) or 'keine')
    for n in schlecht: u = U[beste[n]]; print('  %s  %.2f  gleich %.3f  %.1f Z/s  %d Hz  %.1f dB  Pause %.2f  | %s' % (beste[n], strafe(u), u['gleich'], u['tempo'], u['hoehe'], u['laut'], u['pause'], u['gehoert'][:120]))
    if '--uebernehmen' in sys.argv:
        ziel = os.path.join(H, 'ton', 'stimme'); os.makedirs(ziel, exist_ok=True); Z = {}
        for n in T:
            if n not in beste: continue
            k = beste[n]; a, sr = sf.read(os.path.join(ordner, k + '.wav'), dtype='float32'); sf.write(os.path.join(ziel, '%03d.flac' % n), a, sr, subtype='PCM_24'); Z[str(n)] = dict(dauer=U[k]['dauer'], saetze=U[k]['saetze'], worte=U[k]['worte'])
        json.dump(Z, open(os.path.join(H, 'ton', 'zeiten.json'), 'w'), indent=0); print('übernommen:', len(Z), 'Zeilen')
