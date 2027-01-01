"""Mischt Stimme, Musik und Geräusche zum Filmton.

python ton/mischen.py                       ganzer Film nach ton/film.wav (48 kHz, Stereo, 24 Bit)
python ton/mischen.py --von 601 --bis 618   nur diese Nummern, nach ton/ausschnitt.wav
    --ziel datei.wav    andere Zieldatei          --spuren         Stimme, Musik, Geräusche zusätzlich einzeln (ton/spur-*.wav)
    --ohne stimme,musik,geraeusche                einzelne Spuren weglassen
    --platzhalter ordner    Ersatzstimme NNN.wav, solange ton/stimme/NNN.flac fehlt (sonst ein leises Summen)
    --stimme-db 2.5     der eine feste Wert, um den alle Sätze gemeinsam lauter werden. Ohne Angabe: so viel wie für −16 LUFS nötig, höchstens bis die lauteste
                        Stelle der Stimme an −1,9 dBTP stößt (sonst würde sie übersteuern, und begrenzt wird die Stimme nie)

Die Stimme wird nur an ihre Stelle gelegt (und von 24 auf 48 kHz umgerechnet). Alles andere richtet sich nach ihr: Musik und Geräusche weichen aus,
der Abstand wird pro Satz nachgemessen, und wo es zu laut würde, gehen nur Musik und Geräusche zurück."""
import argparse, time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from scipy.ndimage import minimum_filter1d, maximum_filter1d
from klang import *
import geraeusche, musik, noten, plan
import soundfile as sf
BEZUG = -16.        # für diese Stimmlautheit (LUFS) sind alle Pegel in plan.py und noten.py gedacht
AUSWEICHEN = (8., 3.)       # dB, um die Musik / Geräusche unter der Stimme zurückgehen
ABSTAND = (14., 12.)        # dB, die Musik / Geräusche in jedem Satz unter der Stimme liegen sollen. Was lauter wäre, wird zu 80 % zurückgenommen, so bleiben große Stellen größer
DECKEL = db(-1.15)
CR = 100            # Regelkurven: Werte pro Sekunde


# ------------------------------------------------------------ Stimme
def stimme(u, ordner=None, nummern=None):
    """{nr: Ton} und {nr: 'echt' | 'ersatz' | 'summen'}"""
    S, art = {}, {}
    for e in u.plan:
        nr = e['nr']
        if not e['text'] or nummern and nr not in nummern: continue            # stumme Stellen haben keine Stimme
        for p, a in ((HIER + '/stimme/%03d.flac' % nr, 'echt'), ((ordner or '') + '/%03d.wav' % nr, 'ersatz')):
            if os.path.exists(p) and (a == 'echt' or ordner):
                x, sr = sf.read(p, dtype='float32', always_2d=True); x = x.mean(1); S[nr] = x if sr == SR else sg.resample_poly(x, SR // np.gcd(SR, sr), sr // np.gcd(SR, sr)).astype(np.float32); art[nr] = a; break
        else:
            s = e['sprich']; t = zeit(s); x = tief(geraeusche.saege(118 + 9 * np.sin(2.1 * t) + 6 * np.sin(5 * t)), 900) * (.35 + .65 * np.clip(np.sin(TAU * 4.3 * t), 0, 1)); S[nr] = sanft(x, .03, .06) * db(-17 - lufs(x)); art[nr] = 'summen'
    return S, art


def fester_wert(S):
    """Der eine Wert für alle Sätze: bis −16 LUFS, aber nie in die Übersteuerung."""
    l = lufs(np.concatenate(list(S.values()))) + 3.01; s = 20 * np.log10(max(np.abs(sg.resample_poly(x, 4, 1)).max() for x in S.values())); return round(float(min(-16 - l, -1.9 - s)), 1)


# ------------------------------------------------------------ Geräusche
def _klang(a):
    name, kw, lang = a
    if lang is None: return geraeusche.hole(name, **kw)
    s = lang + .6
    if s <= 15 or name in ('motor',): return geraeusche.hole(name, s=round(s, 1), **kw)
    x = np.atleast_2d(geraeusche.hole(name, s=15, **kw))[:, n_(.9):-n_(.9)]; w = n_(1.5); n = n_(s); out = np.zeros((x.shape[0], n + x.shape[1]), np.float32); y = x.copy(); r = np.sin(np.linspace(0, np.pi / 2, w)); y[:, :w] *= r; y[:, -w:] *= r[::-1]; i = 0
    while i < n: out[:, i:i + y.shape[1]] += y; i += y.shape[1] - w
    return out[:, :n]


def _fertig(a):
    """Geräusch stereo, an seinem Ort, eingepegelt."""
    k, pegel, ort = a; x = np.atleast_2d(_klang(k)); x = stereo(x[0] if len(x) == 1 else x, ort)
    if k[2] is not None: x = sanft(x, .4, .5)
    return x * min(db(pegel - staerke(x)), .75 / max(1e-9, np.abs(x).max()))


def _stueck(a): return a[0], a[1].klang()


def legen(ziel, x, t):
    """x (2, n) ab Sekunde t in die Spur addieren."""
    i = int(round(t * SR)); j = max(0, -i); k = min(x.shape[1], ziel.shape[1] - i)
    if k > j: ziel[:, i + j:i + k] += x[:, j:k]


def geraeuschspur(u, a, b, pool):
    """Spur der Geräusche von Sekunde a bis b, jeder Raum mit eigenem Hall."""
    A = []
    for v, w, name, pegel, raum, kw in plan.GRUND:
        x, y = u.am(*v), u.am(*w)
        if x < b and y > a: A.append((x - .3, pegel, 0, raum, (name, kw, y - x)))
    for nr, an, dt, name, pegel, ort, raum, kw in plan.G:
        x = u.am(nr, an, dt); kw = dict(kw)
        if kw.pop('im_satz', 0) and x > u.am(nr, 'ende', .05): continue
        kw = {k: round(max(.2, u.am(*v) - x), 2) if isinstance(v, tuple) else v for k, v in kw.items()}
        if a - 9 < x < b: A.append((x, pegel, ort, raum, (name, kw, None)))
    R = {}
    for (t, _, _, raum, _), x in zip(A, pool.map(_fertig, [(q[4], q[1], q[2]) for q in A], chunksize=6)): R.setdefault(raum, np.zeros((2, n_(b - a) + SR), np.float32)); legen(R[raum], x, t - a)
    out = np.zeros((2, n_(b - a)), np.float32); n = out.shape[1]
    with ThreadPoolExecutor(3) as fp:
        for y in fp.map(lambda q: q[1][:, :n] * (.9 if q[0] in ('weite', 'mine') else 1) + hallen(q[1], q[0])[:, :n], R.items()): out += y
    return hoch(out, 25)


def musikspur(u, a, b, pool):
    out = np.zeros((2, n_(b - a)), np.float32); S = [s for s in noten.stuecke(u) if s.a < b and s.b + s.ausklang > a]
    for t, x in pool.map(_stueck, [(s.a, s) for s in S]): legen(out, x, t - a)
    return out


# ------------------------------------------------------------ Regelkurven
def glaetten(x, s): w = max(3, int(s * CR) | 1); h = np.hanning(w + 2)[1:-1]; return np.convolve(np.pad(x, w // 2, mode='edge'), h / h.sum(), 'valid')
def auf_ton(k, n): return np.interp(np.arange(n) / SR, np.arange(len(k)) / CR, k).astype(np.float32)
def energie(x, n): e = (kgewicht(np.atleast_2d(x)) ** 2).sum(0); w = SR // CR; e = np.pad(e, (0, max(0, n * w - len(e))))[:n * w]; return e.reshape(n, w).mean(1)


def mischen(u, von=None, bis=None, ordner=None, stimme_db=None, ohne=(), laut=print):
    nummern = [e['nr'] for e in u.plan if (von or 0) <= e['nr'] <= (bis or 999)]; a = u.am(nummern[0]); b = u.am(nummern[-1], 'bis') + (1.2 if nummern[-1] == u.plan[-1]['nr'] and bis is None else 0); n = n_(b - a); t0 = time.time(); S, art = stimme(u, ordner); stimme_db = fester_wert(S) if stimme_db is None else stimme_db; lv = lufs(np.concatenate(list(S.values()))) + 3.01 + stimme_db; S = {k: v for k, v in S.items() if k in nummern}; art = {k: art[k] for k in S}; V = np.zeros((2, n), np.float32)
    for nr, x in S.items(): legen(V, np.stack([x, x]) * db(stimme_db) , u.am(nr) - a)
    versatz = lv - BEZUG      # Bezug ist immer die ganze Stimme, damit Ausschnitte genauso klingen wie der Film
    laut('Stimme: fester Wert %+.1f dB für alle Sätze' % stimme_db); laut('Stimme: %d Sätze (%s), %.1f LUFS, Spitze %.1f dBFS' % (len(S), ', '.join('%d %s' % (list(art.values()).count(k), k) for k in sorted(set(art.values()))), lv, 20 * np.log10(np.abs(V).max())))
    with ProcessPoolExecutor(os.cpu_count()) as pool: M = musikspur(u, a, b, pool); laut('Musik fertig nach %.0f s' % (time.time() - t0)); G = geraeuschspur(u, a, b, pool); laut('Geräusche fertig nach %.0f s' % (time.time() - t0))
    M *= db(versatz + 2); G *= db(versatz + .5); m = n * CR // SR + 1
    ev = energie(V, m); aktiv = (ev > max(1e-9, np.percentile(ev[ev > 1e-8], 60) * 10 ** -2.6)).astype(float) if ev.max() > 0 else np.zeros(m)
    w = int(.45 * CR) | 1; aktiv = minimum_filter1d(maximum_filter1d(aktiv, w), w); aktiv = glaetten(maximum_filter1d(aktiv, int(.24 * CR) | 1), .34)
    still = np.ones(m)
    for x, y in plan.STILLE: still[max(0, int((u.am(*x) - a) * CR)):max(0, int((u.am(*y) - a) * CR) + 1)] = 0
    still_k = glaetten(minimum_filter1d(still, 5), .05)
    for X, aus, abst in ((M, AUSWEICHEN[0], ABSTAND[0]), (G, AUSWEICHEN[1], ABSTAND[1])):
        k = -aus * aktiv; X *= auf_ton(db(k), n); ex = energie(X, m); r = np.zeros(m)
        for e in u.plan:
            if e['nr'] not in S: continue
            i, j = int((e['von'] - a) * CR), int((e['von'] + e['sprich'] - a) * CR); i = max(0, i); d = 10 * np.log10(max(1e-12, ev[i:j].mean()) / max(1e-12, ex[i:j].mean())); r[i:j] = np.minimum(r[i:j], .8 * min(0., d - abst))
        X *= auf_ton(db(glaetten(r, .3)) * still_k, n)
    if 'stimme' in ohne: V *= 0
    if 'musik' in ohne: M *= 0
    if 'geraeusche' in ohne: G *= 0
    # Spitzen: nur Musik und Geräusche geben nach, die Stimme nie
    B = M + G; c = DECKEL; need = np.ones(n, np.float32); zu = np.abs(V + B) > c; q = np.where(zu, np.clip((c - np.abs(V)) / np.maximum(np.abs(B), 1e-9), .05, 1), 1).min(0); need = np.minimum(need, q); w = n_(.012) | 1; h = np.hanning(w + 2)[1:-1].astype(np.float32); g = np.clip(sg.oaconvolve(np.pad(minimum_filter1d(need, w), w // 2, mode='edge'), h / h.sum(), 'valid'), 0, 1).astype(np.float32); M *= g; G *= g
    X = V + M + G
    if bis is None or nummern[-1] == u.plan[-1]['nr']: k = n_(.25); X[:, -k:] *= np.linspace(1, 0, k)
    laut('Gemischt nach %.0f s: %.1f LUFS, Spitze %.2f dBFS, Spitzenschutz höchstens %.1f dB' % (time.time() - t0, lufs(X), 20 * np.log10(np.abs(X).max()), 20 * np.log10(g.min()))); return dict(ton=X, stimme=V, musik=M, geraeusche=G, a=a, b=b, nummern=nummern, art=art)


def aufraeumen(tage=14):
    for f in os.listdir(CACHE):
        p = os.path.join(CACHE, f)
        if os.path.getmtime(p) < time.time() - tage * 86400: os.remove(p)


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--von', type=int); p.add_argument('--bis', type=int); p.add_argument('--ziel'); p.add_argument('--spuren', action='store_true'); p.add_argument('--ohne', default=''); p.add_argument('--platzhalter'); p.add_argument('--stimme-db', type=float); q = p.parse_args(); u = Uhr()
    r = mischen(u, q.von, q.bis, q.platzhalter, q.stimme_db, q.ohne.split(',')); ziel = q.ziel or os.path.join(HIER, 'ausschnitt.wav' if q.von or q.bis else 'film.wav'); sf.write(ziel, r['ton'].T, SR, subtype='PCM_24'); print('%s  %.1f s' % (ziel, r['ton'].shape[1] / SR)); aufraeumen()
    if q.spuren: [sf.write(os.path.join(HIER, 'spur-%s.wav' % k), r[k].T, SR, subtype='PCM_24') for k in ('stimme', 'musik', 'geraeusche')]
