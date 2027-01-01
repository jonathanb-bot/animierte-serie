"""Die Filmmusik: Noten als Code, gespielt von fluidsynth mit FluidR3 (MIT), dazu errechnete Flächen.
Jedes Stück läuft von Anker zu Anker im Zeitplan. Die Taktzahl und das Tempo passen sich so an, dass immer ganze Takte hineinpassen.

Leitmotiv „Null“: der Dreiklang fällt von oben, Oktave, Quinte, Terz … und der Grundton, auf den alles zuläuft, bleibt aus (Stück.null).
Nur ein einziges Mal erklingt er: 725, „Mein Schöpfer“. Kaels zweites Gesicht ist der Groove aus Bass und Schnipsen (Stück.groove).
python ton/musik.py            Liste aller Stücke mit Zeiten, Takten, Tempo
python ton/musik.py glocke     ein Stück allein nach ton/pruefung/musik-glocke.wav"""
import shutil, struct, subprocess, tempfile
from klang import *

# General-MIDI-Instrumente
I = dict(epiano=4, orgel=19, gitclean=27, gedaempft=28, ebass=33, bundlos=35, synthchor=54, klavier=0, celesta=8, glock=9, spieluhr=10, vibra=11, marimba=12, xylo=13, glocken=14, akkordeon=21, gitarre=24, kbass=32, geige=40, bratsche=41, cello=42, kontrabass=43, tremolo=44, zupf=45, harfe=46, pauke=47,
         streicher=48, leise_streicher=49, chor=52, uh=53, trompete=56, posaune=57, tuba=58, horn=60, blech=61, oboe=68, fagott=70, klarinette=71, piccolo=72, floete=73, taiko=116)
DUR, MOLL = (0, 2, 4, 5, 7, 9, 11), (0, 2, 3, 5, 7, 8, 10)
TON = {'C': 0, 'Cis': 1, 'Des': 1, 'D': 2, 'Dis': 3, 'Es': 3, 'E': 4, 'F': 5, 'Fis': 6, 'Ges': 6, 'G': 7, 'Gis': 8, 'As': 8, 'A': 9, 'B': 10, 'H': 11}
ART = {'': (0, 4, 7), 'm': (0, 3, 7), '7': (0, 4, 7, 10), 'maj7': (0, 4, 7, 11), 'm7': (0, 3, 7, 10), 'sus': (0, 5, 7), 'sus2': (0, 2, 7), 'dim': (0, 3, 6), '+': (0, 4, 8), 'm6': (0, 3, 7, 9), '5': (0, 7), 'add9': (0, 4, 7, 14), 'madd9': (0, 3, 7, 14), 'dim7': (0, 3, 6, 9), '#4': (0, 4, 6, 7)}
def akkord(name):
    """'Hm7/Fis' -> (Basston 0–11, Tonklassen)"""
    a, _, b = name.partition('/'); g = max((t for t in TON if a.startswith(t) and a[len(t):] in ART), key=len); r = TON[g]; return TON[b] if b else r, [r + i for i in ART[a[len(g):]]]


def lage(toene, mitte, vorher=None):
    """Akkord in enge Lage um mitte, möglichst nah am vorigen Akkord (Stimmführung)."""
    p = sorted({t % 12 for t in toene}); k = []
    for o in range(1, 9):
        for i in range(len(p)): v = [x + 12 * o for x in p[i:]] + [x + 12 * (o + 1) for x in p[:i]]; k.append(v)
    z = lambda v: abs(np.mean(v) - mitte) * (1 if vorher is None else .5) + (0 if vorher is None else np.mean([min(abs(a - b) for b in vorher) for a in v]) * 2); return min(k, key=z)


# ------------------------------------------------------------ Ein Stück
class Stueck:
    def __init__(s, u, name, von, bis, bpm, takt=4, lufs=-25., raum='saal', hall=.32, hart=False, klang_aus=2.5, genau=False):
        s.u, s.name, s.a, s.b, s.vt, s.pegel, s.raum, s.hall, s.hart, s.ausklang = u, name, von, bis, takt, lufs - 3 * np.clip((-17 - lufs) / 4, 0, 1), raum, hall, hart, klang_aus
        s.takte = int(np.ceil((bis - von) * bpm / 60 / takt - .05)) if genau else max(1, round((bis - von) * bpm / 60 / takt)); s.beats = s.takte * takt; s.sek = 60 / bpm if genau else (bis - von) / s.beats; s.bpm = 60 / s.sek; s.spuren = {}; s.noten = []; s.regler = []; s.extra = []; s.schnipse = []; s.atem = []; s.r = zufall('stueck', name)

    def t(s, beat): return beat * s.sek                       # Viertel -> Sekunden im Stück
    def beat(s, nr, anker=0, dt=0.): return (s.u.am(nr, anker, dt) - s.a) / s.sek
    def takt(s, nr, anker=0): return int(np.clip(round(s.beat(nr, anker) / s.vt), 0, s.takte))

    def ziel(s, h, *paare):
        """Akkordfolge auf Stücklänge bringen und Takte festlegen: (Takt oder (nr, anker, dt), Akkord). So trifft Idas Zeichen auch bei neuen Zeiten immer seinen Akkord."""
        h = [h[i % len(h)] for i in range(s.takte + 1)]
        for k, a in paare:
            k = int(s.beat(*k) / s.vt) if isinstance(k, tuple) else k
            if 0 <= k < len(h): h[k] = a
        return h

    def spur(s, name, prog, laut=100, ort=0., verstimmt=0.):
        """Eine Stimme. verstimmt in Cent."""
        s.spuren[name] = dict(prog=prog if isinstance(prog, int) else (-1 if prog == 'schlag' else -2 if prog == 'besen' else I[prog]), laut=laut, ort=ort, cent=verstimmt); return name

    def n(s, spur, beat, dauer, hoehe, vel=80, mensch=.008):
        """Eine Note oder ein Akkord (Liste). beat in Vierteln."""
        for h in (hoehe if isinstance(hoehe, (list, tuple, np.ndarray)) else [hoehe]): s.ns(spur, s.t(beat) + (s.r.normal(0, mensch) if beat > .01 else 0), dauer * s.sek, h, vel + s.r.normal(0, 3))
    def ns(s, spur, sek, dauer, hoehe, vel=80):
        """Note in Sekunden seit Stückbeginn."""
        if isinstance(hoehe, (list, tuple)): return [s.ns(spur, sek, dauer, h, vel) for h in hoehe]
        if sek > -.02 and sek < s.b - s.a + (0 if s.hart else .6) and 0 < hoehe < 128: s.noten.append([spur, max(0., sek), max(.03, dauer), int(round(hoehe)), int(np.clip(vel, 1, 127))])
    def schwellen(s, spur, *p):
        """Lautstärkeverlauf (Viertel, 0–1)."""
        b = np.arange(p[0][0], p[-1][0] + .01, .25); s.regler += [(spur, s.t(x), v) for x, v in zip(b, np.interp(b, [q[0] for q in p], [q[1] for q in p]))]
    def pause(s, nr, anker, dt, bis): s.atem.append((s.u.am(nr, anker, dt) - s.a, s.u.am(*bis) - s.a))

    # ---- Bausteine
    def flaeche(s, spur, h, mitte=62, vel=60, ab=0, bis=None, lang=1, bind=1.04):
        """Liegende Akkorde, einer pro lang Takte, mit Stimmführung."""
        v = None; bis = s.takte if bis is None else bis
        for k in range(ab, bis, lang): v = lage(akkord(h[(k // lang) % len(h)])[1], mitte, v); s.n(spur, k * s.vt, min(lang, bis - k) * s.vt * bind, v, vel)
    def bass(s, spur, h, okt=3, muster=((0, 3.8, 0, 1.),), vel=75, ab=0, bis=None, lang=1):
        """muster: (Viertel, Dauer, Abstand vom Grundton in Halbtönen, Stärke)"""
        for i, k in enumerate(range(ab, s.takte if bis is None else bis)):
            g = akkord(h[(k // lang) % len(h)])[0]; g = g + 12 * okt if g < 8 else g + 12 * okt - 12
            for b, d, x, q in muster: s.n(spur, k * s.vt + b, d, g + x, vel * q)
    def brechung(s, spur, h, mitte=67, muster=(0, 1, 2, 3, 2, 1), schritt=.5, dauer=None, vel=62, ab=0, bis=None, lang=1):
        v = None
        for i, k in enumerate(range(ab, s.takte if bis is None else bis)):
            if k % lang == 0 or v is None: v = lage(akkord(h[(k // lang) % len(h)])[1], mitte, v)
            w = list(v) + [x + 12 for x in v] + [x + 24 for x in v] + [x + 36 for x in v]
            for j in range(int(s.vt / schritt)):
                q = muster[j % len(muster)]
                if q is not None: s.n(spur, k * s.vt + j * schritt, dauer or schritt * 1.8, w[q], vel * (1.12 if j == 0 else .92))
    def nach(s, spur, h, mitte=62, schlaege=(1, 2, 3), dauer=.3, vel=58, ab=0, bis=None, lang=1):
        """Nachschlagende Akkorde (hm-ta-ta)."""
        v = None
        for i, k in enumerate(range(ab, s.takte if bis is None else bis)):
            if k % lang == 0 or v is None: v = lage(akkord(h[(k // lang) % len(h)])[1], mitte, v)
            for b in schlaege: s.n(spur, k * s.vt + b, dauer, v, vel)
    def null(s, spur, beat, ton='D', moll=1, okt=5, schritt=1., vel=80, grund=0, lang=1.):
        """Leitmotiv: 8–5–3 und dann die Lücke. grund=1 spielt den fehlenden Ton."""
        g = TON[ton] + 12 * (okt + 1)
        for i, x in enumerate((12, 7, 4 - moll) + ((0,) if grund else ())): s.n(spur, beat + i * schritt, schritt * (lang if i < 2 else lang * 1.15 if i == 2 else 4), g + x, vel * (1, .94, 1.04, 1.1)[i], .004)
    def null_am(s, spur, nr, anker, dt=0., toene=(74, 69, 65), takt=.34, vel=80, lang=1.):
        """Das Leitmotiv in Sekunden, genau auf einen Anker gelegt."""
        t0 = s.u.am(nr, anker, dt) - s.a
        for i, h in enumerate(toene):
            for q in (h if isinstance(h, (list, tuple)) else (h,)): s.ns(spur, t0 + i * takt, takt * lang, q, vel)
    def groove(s, bass, h, ab=0, bis=None, vel=88, schnips=1., okt=2):
        """Kaels Groove: Bass mit Lücken (die Eins ist kurz, die Vier fehlt), Schnipsen auf 2 und 4."""
        bis = s.takte if bis is None else bis
        for k in range(ab, bis):
            g = akkord(h[k % len(h)])[0]; g = g + 12 * (okt + 1) if g < 9 else g + 12 * okt
            m = ((0, .45, 12, 1), (.75, .2, 0, .8), (1.5, .4, 7, .9), (2.25, .2, 10, .8), (2.5, .7, 0, 1)) if k % 2 == 0 else ((0, .45, 12, 1), (.75, .2, 7, .8), (1.5, .4, 3, .9), (2.25, .2, 5, .8), (2.5, .4, 7, .95))
            for b, d, x, q in m: s.n(bass, k * s.vt + b, d, g + x - 12 * (x > 9), vel * q, .006)
            if schnips: s.schnipse += [(s.t(k * s.vt + b), schnips) for b in (1, 3)]
    def schnips_am(s, nr, anker, dt=0., laut=1.): s.schnipse.append((s.u.am(nr, anker, dt) - s.a, laut))
    def akzent(s, spur, nr, anker, dt, hoehe, dauer=.5, vel=100):
        for h in (hoehe if isinstance(hoehe, (list, tuple)) else [hoehe]): s.ns(spur, s.u.am(nr, anker, dt) - s.a, dauer, h, vel)
    def klangflaeche(s, toene, von=0, bis=None, laut=.05, hell=900, ein=2., aus=2.):
        """Errechnete Fläche: leicht gegeneinander verstimmte weiche Töne."""
        s.extra.append((list(toene), s.t(von), s.t(s.beats if bis is None else bis), laut, hell, ein, aus))

    # ---- Klingen lassen
    def _schnitte(s):
        out = []
        for sp, t, d, h, v in s.noten:
            for a, b in s.atem:
                if a - .01 <= t < b: break
                if t < a < t + d: d = a - t
            else: out.append((sp, t, d, h, v))
        return sorted(out, key=lambda q: (q[1], q[3]))

    def daten(s): return [s._schnitte(), s.spuren, [(a, round(t, 3), round(v, 3)) for a, t, v in s.regler], s.extra, [(round(t, 3), v) for t, v in s.schnipse], s.atem, s.raum, s.hall, s.hart, s.ausklang, s.b - s.a]

    def rechne(s):
        ev = []; kan = {}; frei = [c for c in range(16) if c != 9]
        for name, q in s.spuren.items():
            c = 9 if q['prog'] < 0 else frei.pop(0); kan[name] = c
            if c == 9: ev += [(0, 0, bytes((0xC9, 48 if q['prog'] == -1 else 40)))]                     # Orchesterschlagwerk oder Besen
            else: ev += [(0, 0, bytes((0xC0 | c, q['prog'])))]
            ev += [(0, 1, bytes((0xB0 | c, 7, int(q['laut'])))), (0, 1, bytes((0xB0 | c, 10, int(64 + 62 * q['ort'])))), (0, 1, bytes((0xB0 | c, 11, 110)))]
            if q['cent']: b = int(8192 + q['cent'] / 200 * 8192); ev.append((0, 1, bytes((0xE0 | c, b & 127, b >> 7))))
        for a, t, v in s.regler: ev.append((int(max(0, t) * 1000), 2, bytes((0xB0 | kan[a], 11, int(np.clip(v, 0, 1) * 127)))))
        for a, t, d, h, v in s._schnitte(): ev += [(int(t * 1000), 4, bytes((0x90 | kan[a], h, v))), (int((t + d) * 1000), 3, bytes((0x80 | kan[a], h, 0)))]
        ev.sort(key=lambda e: e[:2]); tr = b'\0\xff\x51\3' + (1000000).to_bytes(3, 'big'); z = 0          # 1 Viertel = 1 s = 1000 Ticks
        def vl(x):
            o = [x & 127]
            while x > 127: x >>= 7; o.insert(0, x & 127 | 128)
            return bytes(o)
        for t, _, m in ev: tr += vl(t - z) + m; z = t
        L = s.b - s.a; tr += vl(max(0, int((L + 3) * 1000) - z)) + b'\xff\x2f\0'; mid = b'MThd' + struct.pack('>IHHH', 6, 0, 1, 1000) + b'MTrk' + struct.pack('>I', len(tr)) + tr; n = n_(L + s.ausklang); x = np.zeros((2, n), np.float32)
        if s.noten:
            import soundfile as sf
            with tempfile.TemporaryDirectory() as d:
                open(d + '/m.mid', 'wb').write(mid); e = subprocess.run([FLUID(), '-ni', '-q', '-g', '.35', '-R', '0', '-C', '0', '-r', str(SR), '-o', 'synth.polyphony=512', '-O', 's24', '-T', 'wav', '-F', d + '/m.wav', klangsatz(), d + '/m.mid'], capture_output=True, text=True)
                if not os.path.exists(d + '/m.wav'): raise RuntimeError('fluidsynth: ' + e.stderr)
                y = sf.read(d + '/m.wav', dtype='float32')[0].T; k = min(n, y.shape[1]); x[:, :k] = y[:, :k]
        for i, (t, v) in enumerate(s.schnipse):
            if any(a - .01 <= t < b for a, b in s.atem) or not 0 <= t < L: continue
            k_ = n_(.12); w = zufall('schnips', s.name, i).standard_normal(k_).astype(np.float32); q = zeit(.12); y = (reso(w, 2250, 500) * 2.2 + .7 * reso(w, 3900, 900)) * np.exp(-q / .011) + .5 * moden(.12, ((1180, .012, 1), (2350, .009, .8)), .0004); y *= .30 * v / np.abs(y).max(); j = n_(t); e = min(n - j, k_); x[:, j:j + e] += np.stack([y * .9, y * .62])[:, :e]
        for toene, von, bis, laut, hell, ein, aus in s.extra:
            m = n_(bis - von + aus); t = np.arange(m) / SR; h = np.clip(t / ein, 0, 1) ** 1.5 * np.clip((m / SR - t) / aus, 0, 1) ** 1.5; r = zufall('fl', s.name, toene); y = np.zeros((2, m), np.float32)
            for h_ in toene:
                f = 440 * 2 ** ((h_ - 69) / 12)
                for c in (0, 1):
                    for dv in (-.0021, .0017): p = TAU * f * (1 + dv * r.uniform(.6, 1.4)) * t + r.random() * 6 + .25 * np.sin(TAU * r.uniform(.07, .2) * t); y[c] += (np.sin(p) + .35 * np.sin(2 * p) * (2 * f < hell * 2) + .16 * np.sin(3 * p) * (3 * f < hell * 2)) * (.7 + .3 * np.sin(TAU * r.uniform(.05, .15) * t + r.random() * 6))
            i = n_(von) if von > 0 else 0; k = min(n - i, m); x[:, i:i + k] += tief(y * h * laut, hell, 1)[:, :k]
        for a, b in s.atem:                                     # im Atemholen klingt der Raum nur nach
            i, j = (int(np.clip(q, 0, n / SR) * SR) for q in (a, b)); g = np.ones(n, np.float32); w = n_(.07); g[i:j] = 0; g = sg.oaconvolve(np.pad(g, w, mode='edge'), np.hanning(w) / np.hanning(w).sum(), 'same')[w:-w]; x *= g
        if s.hart: k = n_(L); x[:, max(0, k - n_(.03)):k] *= np.linspace(1, 0, min(k, n_(.03))); x[:, k:] = 0
        x = x + hallen(x, s.raum, s.hall)[:, :n]; x = x - .30 * band(x, 1500, 4200, 1); x = hoch(x, 28)            # Platz für die Stimme
        if s.hart: k = n_(L); x[:, k:] *= np.exp(-np.arange(n - k) / (.10 * SR))
        x[:, -n_(.8):] *= np.linspace(1, 0, n_(.8)) ** 2; l = lufs(x); return x * db(s.pegel - l)

    def klang(s): return merke(('musik', QUELLE, s.name, s.pegel, s.daten()), s.rechne)


QUELLE = quelltext('klang.py', 'musik.py')
def FLUID():
    p = os.environ.get('FLUIDSYNTH') or shutil.which('fluidsynth')
    if not p: sys.exit('fluidsynth fehlt: siehe ton/einrichten.sh')
    return p
def klangsatz():
    for p in (os.environ.get('KLANGSATZ', ''), HIER + '/klangsatz/FluidR3_GM.sf2', '/usr/share/sounds/sf2/FluidR3_GM.sf2'):
        if p and os.path.exists(p): return p
    sys.exit('Klangsatz FluidR3_GM.sf2 fehlt: bash ton/einrichten.sh')


if __name__ == '__main__':
    from noten import stuecke
    u = Uhr(); S = stuecke(u)
    if len(sys.argv) > 1:
        import soundfile as sf
        os.makedirs(HIER + '/pruefung', exist_ok=True)
        for s in S:
            if s.name in sys.argv[1:]: sf.write(HIER + '/pruefung/musik-%s.wav' % s.name, s.klang().T, SR)
    else:
        for s in S: print('%-12s %6.1f – %6.1f  %3d Takte à %d  %5.1f Schläge/min  %4d Noten  %d Stimmen' % (s.name, s.a, s.b, s.takte, s.vt, s.bpm, len(s.noten), len(s.spuren)))
