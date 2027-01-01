"""Werkzeugkasten für den Ton: Filter, Hüllkurven, Hall, Ort im Stereobild, Lautheit, Zwischenspeicher. Alles mit 48 kHz, float32."""
import hashlib, json, os, sys, zlib
import numpy as np
from scipy import signal as sg
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HIER, os.path.dirname(HIER)]
SR = 48000
CACHE = os.path.join(HIER, 'cache')
TAU = 2 * np.pi


# ------------------------------------------------------------ Grundlagen
def n_(s): return max(1, int(round(s * SR)))
def zeit(s): return np.arange(n_(s)) / SR
def db(x): return 10 ** (x / 20)
def zufall(*k): return np.random.default_rng(zlib.crc32(repr(k).encode()))
def rausch(s, *k): return zufall('r', *k).standard_normal(n_(s)).astype(np.float32)
def kurve(s, *p):
    """Linienzug aus (Sekunde, Wert)."""
    return np.interp(zeit(s), [a for a, _ in p], [b for _, b in p])


def sanft(x, ein=.01, aus=.01):
    """Weiche Ränder, damit nichts klickt."""
    x = np.array(x, dtype=np.float32); n = x.shape[-1]; a, b = min(n, n_(ein)), min(n, n_(aus))
    x[..., :a] *= .5 - .5 * np.cos(np.pi * np.arange(a) / a); x[..., n - b:] *= .5 + .5 * np.cos(np.pi * np.arange(1, b + 1) / b); return x


def wandern(s, tempo, *k):
    """Langsam wandernde Zufallskurve zwischen 0 und 1, tempo = Wechsel pro Sekunde."""
    m = int(s * tempo) + 4; p = zufall('w', *k).random(m); x = zeit(s) * tempo; i = x.astype(int); f = x - i; f = f * f * (3 - 2 * f); return p[i] * (1 - f) + p[i + 1] * f


# ------------------------------------------------------------ Filter
def _butter(x, f, art, o): return sg.sosfilt(sg.butter(o, f, art, fs=SR, output='sos'), x).astype(np.float32)
def tief(x, f, o=2): return _butter(x, min(f, 23000), 'low', o)
def hoch(x, f, o=2): return _butter(x, f, 'high', o)
def band(x, a, b, o=2): return _butter(x, (a, min(b, 23000)), 'band', o)


def reso(x, f, breite):
    b, a = sg.iirpeak(f, f / breite, fs=SR); return sg.lfilter(b, a, x).astype(np.float32)


def formen(x, g):
    """Rauschen im Spektrum formen: g(f, t) -> Verstärkung, f als Spalte, t als Zeile."""
    n = len(x); f, t, Z = sg.stft(x, SR, nperseg=2048, noverlap=1536); return sg.istft(Z * g(f[:, None], t[None, :]), SR, nperseg=2048, noverlap=1536)[1][:n].astype(np.float32)


def glocke(mitte, oktaven):
    """Durchlass um eine wandernde Mitte herum, für formen(). mitte(t) in Hertz."""
    return lambda f, t: np.exp(-.5 * (np.log2(np.maximum(f, 20) / mitte(t)) / oktaven) ** 2)


def moden(s, liste, anschlag=.0015):
    """Angeschlagener Körper: Summe ausklingender Töne (Hertz, Ausklang in Sekunden, Stärke)."""
    t = zeit(s); x = sum(a * np.sin(TAU * f * t) * np.exp(-t / d) for f, d, a in liste if f < 20000); return (x * np.minimum(1, t / anschlag)).astype(np.float32)


# ------------------------------------------------------------ Stereo und Raum
def stereo(x, ort=0.):
    """ort −1 links, +1 rechts, gleiche Leistung."""
    if x.ndim == 2: return x * np.array([[min(1, 1 - ort)], [min(1, 1 + ort)]], np.float32)
    w = (ort + 1) * np.pi / 4; return np.stack([x * np.cos(w), x * np.sin(w)]).astype(np.float32)


RAUM = {  # Nachhallzeit, Vorlauf, Höhengrenze, Anteil
    'nah': (.35, .004, 6000, .10), 'zimmer': (.6, .008, 5000, .16), 'flur': (1.7, .016, 4200, .34), 'halle': (2.7, .028, 4800, .34), 'kino': (1.6, .022, 2800, .26),
    'aussen': (.9, .045, 2600, .10), 'mine': (3.2, .030, 2400, .50), 'weite': (4.6, .040, 6500, .50), 'saal': (2.3, .024, 5200, .30)}


def antwort(name):
    """Künstliche Raumantwort: ein paar frühe Rückwürfe, dann Rauschen, dessen Höhen schneller verklingen."""
    rt, vor, hf, _ = RAUM[name]; r = zufall('raum', name); s = rt * 1.25; t = zeit(s); out = []
    for k in (0, 1):
        x = np.zeros(len(t)); w = r.standard_normal(len(t)).astype(np.float32)
        for f0, f1, q in ((90, 500, 1.1), (500, 2000, 1.), (2000, hf, .7), (hf, 15000, .32)):
            if f1 > f0: x += band(w, f0, f1) * np.exp(-6.9 * t / (rt * q))
        x *= np.minimum(1, t / (.012 + .02 * rt)); x /= np.sqrt((x ** 2).sum())
        for _ in range(7): i = n_(r.uniform(.003, .05 + .02 * rt)); x[i] += r.choice((-1, 1)) * r.uniform(.08, .22)
        out.append(np.concatenate([np.zeros(n_(vor)), x]))
    return np.stack(out).astype(np.float32)


def hallen(x, name, anteil=None):
    """Nur der Hall (Stereo), gleich lang wie x plus Nachklang."""
    return (sg.oaconvolve(x, antwort(name), axes=1) * (RAUM[name][3] if anteil is None else anteil)).astype(np.float32)


# ------------------------------------------------------------ Lautheit (BS.1770)
_K = np.array([[1.53512485958697, -2.69169618940638, 1.19839281085285, 1, -1.69065929318241, .73248077421585], [1, -2, 1, 1, -1.99004745483398, .99007225036621]])
def kgewicht(x): return sg.sosfilt(_K, x, axis=-1)


def _bloecke(x, fenster, schritt):
    e = (kgewicht(np.atleast_2d(x)) ** 2).sum(0); c = np.concatenate([[0], np.cumsum(e, dtype=np.float64)]); w = min(len(e), n_(fenster)); i = np.arange(0, len(e) - w + 1, n_(schritt)); return (c[i + w] - c[i]) / w


def lufs(x):
    """Gesamtlautheit mit Schwellen wie ffmpeg ebur128."""
    b = _bloecke(x, .4, .1); b = b[b > 10 ** ((-70 + .691) / 10)]
    if not len(b): return -99.
    b = b[b > b.mean() * .1]; return -.691 + 10 * np.log10(b.mean())


def staerke(x, fenster=.1):
    """Lauteste kurze Stelle, K-gewichtet, in dB. Danach werden Geräusche eingepegelt."""
    return -.691 + 10 * np.log10(max(1e-12, _bloecke(x, fenster, .02).max()))


# ------------------------------------------------------------ Zwischenspeicher
def merke(schluessel, fn):
    """Ergebnis von fn() unter ton/cache ablegen. Der Schlüssel enthält alles, wovon das Ergebnis abhängt."""
    os.makedirs(CACHE, exist_ok=True); p = os.path.join(CACHE, hashlib.sha1(json.dumps(schluessel, sort_keys=True, default=str).encode()).hexdigest()[:20] + '.npy')
    if os.path.exists(p): os.utime(p); return np.load(p)
    x = np.asarray(fn(), np.float32); q = '%s.%d.npy' % (p[:-4], os.getpid()); np.save(q, x); os.replace(q, p); return x


def quelltext(*namen): return hashlib.sha1(b''.join(open(os.path.join(HIER, n), 'rb').read() for n in namen)).hexdigest()[:12]


# ------------------------------------------------------------ Anker im Zeitplan
import zeitplan as Z


class Uhr:
    """Filmsekunden aus dem Zeitplan. am(nr, anker, dt): anker = Wort im Satz ('Wolf', 'Ein#1' = zweites Vorkommen), 's2' = dritter Teilsatz, 'ende' = Sprechende, 'bis' = Satzende mit Pause, Zahl = Sekunde im Satz. Für Szenen, die mitrechnen: ('teil', .2) = Anteil der Satzlänge, ('min' | 'max', (anker, dt), (anker, dt) …) = frühester / spätester davon."""
    def __init__(u):
        u.plan = Z.zeitplan(); u.e = {e['nr']: e for e in u.plan}; u.laenge = u.plan[-1]['bis']

    def am(u, nr, anker=0, dt=0.):
        e = u.e[nr]
        if isinstance(anker, tuple) and anker[0] == 'teil': x = anker[1] * (e['bis'] - e['von'])
        elif isinstance(anker, tuple) and anker[0] == 'sprich': x = anker[1] * e['sprich']
        elif isinstance(anker, tuple): x = (min if anker[0] == 'min' else max)(u.am(nr, *q) for q in anker[1:]) - e['von']
        elif isinstance(anker, (int, float)): x = anker
        elif anker == 'ende': x = e['sprich']
        elif anker == 'bis': x = e['bis'] - e['von']
        elif anker[0] == 's' and anker[1:].isdigit(): i = int(anker[1:]); x = e['saetze'][i] if i < len(e['saetze']) else e['sprich']
        else:
            w, _, k = anker.partition('#')
            if w not in e['text']: raise ValueError('Satz %d: Wort „%s“ steht nicht mehr im Text: %s' % (nr, w, e['text']))
            x = Z.bei(e, w, int(k or 0) + 1)
        return e['von'] + x + dt
