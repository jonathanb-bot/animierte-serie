"""Die Partitur des Films, Stück für Stück. Werkzeuge und Instrumente in musik.py, Anker in klang.py (Uhr.am).
Grundton der Geschichte ist D: Ida in D-Dur, Gefahr in d-Moll, Kap Lumen in F und G, Frau Sonntag als Walzer in Es (immer einen halben Ton daneben)."""
from musik import *
import plan
PIZZ = ((0, .3, 0, 1.), (1, .3, 7, .8), (2, .3, 0, .95), (3, .3, 7, .8))
HMTA = ((0, .5, 0, 1.), (2, .5, 7, .9))


def stuecke(u):
    L = []
    def st(name, von, bis, bpm, takt=4, **k): s = Stueck(u, name, u.am(*von), u.am(*bis), bpm, takt, **k); L.append(s); return s

    # =================================================== 1 · Der Wolf (1–10)
    s = st('jagd', (1, 0), (2, 'Sitz', -.06), 148, lufs=-20, hart=True, hall=.22)
    s.spur('k', 'kontrabass', 120, .15); s.spur('c', 'cello', 110, .3); s.spur('z', 'zupf', 110, -.2); s.spur('t', 'tremolo', 92, -.3); s.spur('p', 'pauke', 112); s.spur('g', 'schlag', 100); s.spur('h', 'posaune', 92, .3)
    for i in range(s.beats * 2):
        x = (38, 38, 41, 38, 44, 43, 41, 37)[i % 8]; s.n('k', i / 2, .28, x, 104 if i % 4 == 0 else 84); s.n('c', i / 2, .28, x + 12, 96 if i % 4 == 0 else 74)
        if i % 2: s.n('z', i / 2, .2, x + 24, 70)
    for b in range(0, s.beats, 2): s.n('g', b, .3, 36, 88)
    s.n('t', 0, s.beats, (62, 65, 68), 74); s.schwellen('t', (0, .35), (s.beats * .6, .7), (s.beats, 1)); q = s.beat(1, 'mich', -.1); s.n('p', q, 1, 38, 118); s.n('h', q, 1.6, (50, 56), 98); s.n('g', q, 1, 49, 84)

    s = st('kerze', (3, 0), (5, 'bis', .0), 104, lufs=-24, hall=.20, raum='zimmer')          # trockener Humor: Zupfbass, Fagott, Ticken
    h = 'Dm Dm Gm A'.split(); s.spur('b', 'kontrabass', 105, .1); s.spur('z', 'zupf', 105, -.25); s.spur('f', 'fagott', 92, .3); s.spur('k', 'klarinette', 84, -.35); s.spur('s', 'schlag', 70, .2)
    s.bass('z', h, 3, PIZZ, 92); s.nach('z', h, 62, (1.5, 3.5), .2, 66)
    for k in range(0, s.takte, 2):
        for b, d, x in ((0, .4, 50), (.5, .4, 53), (1, .4, 57), (1.75, .2, 56), (2, .9, 57), (4.5, .4, 55), (5, .4, 53), (5.5, .4, 52), (6, 1.4, 50)): s.n('f', k * 4 + b, d, x, 76)
    for i in range(s.beats): s.n('s', i + .5, .1, 76 if i % 2 else 77, 44)
    s.akzent('k', 4, 'Rang Kerze', .55, 74, .12, 72); s.akzent('k', 4, 'Rang Kerze', .72, 69, .30, 72); s.pause(4, 'ende', -.25, (5, 0, .55)); s.pause(5, 'Hunger', .0, (5, 'bis', 1))

    s = st('hunger', (6, 0), (7, 0), 92, lufs=-25, hall=.3); s.spur('z', 'zupf', 100, -.2); s.spur('k', 'klarinette', 80, .25); s.spur('c', 'cello', 86)
    for i, x in enumerate((50, 57, 62, 57)): s.n('z', i, .3, x, 80)
    q = s.beat(6, 's1'); s.n('c', q, 3.4, (50, 57), 62); s.n('k', q + .5, .5, 69, 62); s.n('k', q + 1, .5, 72, 62); s.n('k', q + 1.5, 2, 74, 66)

    s = st('geheimnis', (7, 0), (11, 0), 72, lufs=-25, hall=.42, raum='halle')
    h = 'Dm Dm B Gm Dm A'.split(); s.spur('s', 'leise_streicher', 95); s.spur('b', 'kontrabass', 92, .2); s.spur('c', 'celesta', 92, -.3); s.spur('v', 'cello', 104, .25); s.spur('z', 'zupf', 80, .3); s.spur('u', 'uh', 70)
    s.flaeche('s', h, 57, 58); s.bass('b', h, 3, vel=58); s.brechung('c', h, 77, (2, None, 1, None, 0, None, 1, None), .5, .6, 50)
    for i in range(s.beats): s.n('z', i, .15, 38 if i % 4 == 0 else 50, 46)
    q = s.beat(9); s.n('u', q, s.beat(10) - q, (50, 51), 50); s.zeichen('v', 10, 'meine', 0, (57, 62, 64, 65), .36, 2.6, 84); s.akzent('b', 10, 'geholt', 0, (26, 38), 2.2, 92)

    # =================================================== 2 · Die Laterne (11–27)
    s = st('tiere', (11, 0), (13, 0), 132, 3, lufs=-24, hall=.34, raum='halle')                  # Weltregel, neugieriger Walzer
    h = 'D D G Em A D Hm G'.split(); s.spur('z', 'zupf', 100, -.2); s.spur('h', 'harfe', 96, .3); s.spur('f', 'floete', 78, -.3); s.spur('g', 'glock', 62, .35); s.spur('s', 'streicher', 80)
    s.bass('z', h, 3, ((0, .5, 0, 1),), 84); s.nach('z', h, 62, (1, 2), .25, 56); s.brechung('h', h, 69, (0, 1, 2, 3, 4, 3), .5, .9, 52); s.flaeche('s', h, 62, 44)
    for k in range(0, s.takte - 3, 4):
        for b, d, x in ((0, 1.8, 78), (2, .9, 81), (3, 1.8, 83), (5, .9, 79), (6, .9, 76), (7, .9, 78), (8, .9, 79), (9, 2.6, 81)): s.n('f', k * 3 + b, d, x, 64)
    s.akzent('g', 11, 'steht', 0, (86, 90, 93), .8, 70)

    s = st('raenge', (13, 0), (14, 0), 120, lufs=-21, hall=.34, raum='halle', klang_aus=2.)     # fünf Ränge, fünf immer größere Akkorde
    for n, p, l, o in (('z', 'zupf', 110, -.3), ('v', 'vibra', 90, .3), ('s', 'streicher', 100, 0), ('h', 'horn', 100, -.2), ('t', 'trompete', 84, .3), ('p', 'pauke', 105, 0), ('g', 'schlag', 92, 0)): s.spur(n, p, l, o)
    for i, (x, sp) in enumerate((((62, 66), 'z'), ((64, 67, 71), 'zv'), ((66, 69, 74), 'zvs'), ((67, 71, 74, 79), 'zvsh'), ((57, 64, 69, 73, 76, 81), 'zvshtpg'))):
        for a in sp: s.akzent(a, 13, 's%d' % i, 0, {'p': 45, 'g': 49}.get(a, [q - (12 if a == 'h' else 0) for q in x]), .28 if i < 4 else .9, 62 + 11 * i)

    s = st('nachtmaerchen', (14, 0), (15, 0), 76, lufs=-25, hall=.5, raum='weite')
    h = 'Dm B Gm A'.split(); s.spur('c', 'celesta', 96, -.3); s.spur('u', 'uh', 80, 0); s.spur('h', 'harfe', 88, .3); q = s.beat(14, 'Aber'); s.flaeche('u', h, 62, 56); s.brechung('h', h, 69, (0, 1, 2, 3, 4, 5, 4, 3), .5, 1.5, 48); s.n('c', q, .4, 81, 62); s.n('c', q + .5, .4, 79, 58); s.n('c', q + 1, .4, 77, 56); s.n('c', q + 1.5, 2, 76, 58)

    s = st('ida', (15, 0), (17, 0), 88, 3, lufs=-23, hall=.36)                                     # Ida, warm, zum ersten Mal das Thema
    h = 'D Hm G A Em G D A'.split(); s.spur('g', 'gitarre', 96, -.2); s.spur('o', 'spieluhr', 88, .2); s.spur('s', 'leise_streicher', 84); s.spur('f', 'floete', 80, .3); s.spur('h', 'harfe', 90, -.3)
    s.brechung('g', h, 62, (0, 1, 2, 3, 2, 1), .5, 1, 62); s.flaeche('s', h, 64, 50)
    for k, w in zip(range(0, s.takte, 2), ((69, 74, 76, 78), (74, 76, 78, 81), (83, 81, 78, 79), (78, 76, 74, 76))): [s.n('o', k * 3 + i, .9, x, 66) for i, x in enumerate(w[:3])]; s.n('o', k * 3 + 3, 2.8, w[3], 74)
    q = s.beat(16, 'leuchtet'); s.schwellen('s', (0, .6), (max(1, q - 2), .7), (s.beats, 1)); s.n('h', q - .5, 2, (62, 66, 69), 72); [s.n('h', q + i * .12, 2, x, 74) for i, x in enumerate((74, 78, 81, 86, 90))]; s.n('f', q, 4, 81, 70)

    s = st('fieber', (17, 0), (18, 0), 66, lufs=-25, hall=.5, raum='weite')
    s.spur('k', 'klavier', 84, -.1); s.spur('v', 'vibra', 76, .3); s.spur('s', 'leise_streicher', 84); q = s.beat(17, 'kein Zimmer', -.35); h = 'Hm G Em7 Asus'.split(); s.brechung('k', h, 66, (0, None, 2, None, 1, None, 2, None), .5, 1, 52, 0, max(1, int(q // 4))); s.flaeche('s', h, 59, 50)
    s.klangflaeche((38, 50, 57, 64, 69), q, None, .05, 1300, 1.2, 2.5); s.n('v', q, 4, (69, 76, 81), 58)

    s = st('nacht_wird_genannt', (18, 0), (19, 0), 66, lufs=-20, hall=.5, raum='weite')          # Das große Geheimnis: Chor und Horn, Thema in Moll
    h = s.ziel('Dm Gm'.split(), ((18, 's2', 1.2), 'B'), (s.takte - 1, 'B')); s.spur('u', 'chor', 92); s.spur('s', 'streicher', 92); s.spur('b', 'kontrabass', 108); s.spur('h', 'horn', 104, -.25); s.spur('p', 'pauke', 96); s.spur('c', 'celesta', 84, .4)
    s.flaeche('u', h, 62, 62); s.flaeche('s', h, 57, 62); s.bass('b', h, 3, vel=74); s.schwellen('u', (0, .35), (s.beats * .6, .75), (s.beats, 1)); s.schwellen('s', (0, .4), (s.beats * .6, .75), (s.beats, 1)); s.zeichen('h', 18, 's2', -.15, (57, 62, 64, 65), .36, 3, 92); s.akzent('p', 18, 'Nacht', 0, 38, 2, 100); [s.akzent('c', 18, 'Nacht', .1 + i * .14, x, 1, 60) for i, x in enumerate((86, 89, 93, 98))]

    s = st('werkbank', (19, 0), (22, 0), 104, 3, lufs=-24, hall=.3)                                 # Laterne bauen: Walzer mit Spieluhr
    h = 'D A/Cis Hm G D Em A A'.split(); s.spur('g', 'gitarre', 98, -.25); s.spur('o', 'spieluhr', 86, .25); s.spur('z', 'zupf', 84, .1); s.spur('s', 'leise_streicher', 76); s.spur('k', 'klarinette', 80, -.35)
    s.bass('z', h, 3, ((0, .5, 0, 1),), 78); s.brechung('g', h, 64, (None, None, 1, 2, 3, 2), .5, .9, 56); s.flaeche('s', h, 64, 42)
    for k in range(0, s.takte, 8):
        for i, (b, d, x) in enumerate(((0, .9, 69), (1, .9, 74), (2, .9, 76), (3, 2.6, 78), (6, .9, 74), (7, .9, 76), (8, .9, 78), (9, 2.6, 81), (12, .9, 83), (13, .9, 81), (14, .9, 78), (15, 2.6, 79), (18, .9, 78), (19, .9, 76), (20, .9, 73), (21, 2.6, 76))): s.n('o' if k % 16 == 0 else 'k', k * 3 + b, d, x + (12 if k % 16 == 0 else 0), 66)
    s.pause(21, 'ausgeht', .35, (21, 's2', -.1))

    s = st('abschied', (22, 0), (24, 'Dreimal', -.25), 84, lufs=-24, hall=.36)
    h = 'D G Em A D G Em A'.split(); s.spur('g', 'gitarre', 94, -.2); s.spur('s', 'streicher', 82); s.spur('b', 'kontrabass', 84, .1); s.spur('o', 'oboe', 76, .25); s.brechung('g', h, 62, (0, 1, 2, 3, 4, 3, 2, 1), .5, 1, 58); s.flaeche('s', h, 64, 50); s.bass('b', h, 3, vel=60); s.thema('o', 'D', DUR, 5, 62, 0, None, (2, 3))

    s = st('zeichen', (24, 'Dreimal', -.25), (25, 0, .2), 60, lufs=-23, hall=.5, raum='weite', klang_aus=3)   # Das Zeichen, Spieluhr allein
    s.spur('o', 'spieluhr', 112, .1); s.spur('c', 'celesta', 90, -.1); s.spur('s', 'leise_streicher', 66); s.zeichen('o', 24, 'Dreimal', 0, (81, 86, 88, 90), vel=96); s.zeichen('c', 24, 'Dreimal', 0, (69, 74, 76, 78), vel=66); s.zeichen('o', 24, 's3', -.1, (81, 86, 88, 93), vel=84, lang=3); s.n('s', .2, s.beats - .4, (50, 57, 62, 66), 46)

    s = st('dauerlicht', (25, 'aufgehört', .1), (27, 0), 63, lufs=-26, hall=.46, raum='weite')      # Verlust
    h = s.ziel('Dm Dm/C B Gm'.split(), ((26, 's1', 1.5), 'Dm'), (s.takte - 1, 'B')); s.spur('k', 'klavier', 90, -.1); s.spur('c', 'cello', 100, .2); s.spur('s', 'leise_streicher', 74); s.n('k', .2, 5, (38, 50), 62); q = max(1, s.takt(26)); s.flaeche('s', h, 57, 46, q); s.zeichen('c', 26, 's1', 0, (57, 62, 64, 65), .42, 2.5, 78); s.akzent('k', 26, 'Nicht mal', .2, (65, 69), 1.5, 52); s.akzent('k', 26, 'vor mir', .2, (62, 65), 3, 48)

    s = st('neun_tage', (27, 0), (28, 0), 96, lufs=-24, hall=.3)                                    # Ticken, Vorwärtsdrang
    h = 'Dm Dm B A'.split(); s.spur('z', 'zupf', 100, -.1); s.spur('c', 'cello', 92, .25); s.spur('s', 'streicher', 84); s.spur('t', 'schlag', 70, .3); s.brechung('z', h, 57, (0, 2, 1, 2, 0, 2, 1, 2), .5, .2, 66); s.bass('c', h, 3, vel=66); s.flaeche('s', h, 62, 50); s.schwellen('s', (0, .25), (s.beats, 1)); [s.n('t', i, .1, 76 + i % 2, 52) for i in range(s.beats)]; s.akzent('z', 27, 'neun Tage', .0, (45, 57, 61, 64), .3, 96)

    # =================================================== 3 · Kap Lumen (28–42)
    s = st('kap_lumen', (28, 0), (31, 0), 126, lufs=-23, hall=.28)                                    # frech, federnd, zu hell
    h = 'F F/A B C F Dm Gm C'.split(); s.spur('b', 'kontrabass', 108, .1); s.spur('z', 'zupf', 98, -.25); s.spur('m', 'marimba', 92, .3); s.spur('k', 'klarinette', 86, -.3); s.spur('p', 'piccolo', 62, .35); s.spur('s', 'schlag', 76, .1); s.spur('h', 'horn', 84, -.1); s.spur('st', 'streicher', 92); s.spur('be', 'schlag', 80)
    s.bass('b', h, 3, HMTA, 92); s.nach('z', h, 65, (1, 3), .2, 70); s.brechung('m', h, 69, (0, 2, 1, None, 2, 1, None, 0), .5, .25, 58)
    for k in range(2, s.takte, 4):
        for b, d, x in ((0, .3, 72), (.5, .3, 77), (1, .3, 79), (1.5, 1.2, 81), (3, .3, 79), (3.5, .3, 77), (4, .45, 79), (4.5, .45, 76), (5, .45, 74), (5.5, 1.6, 72)): s.n('k', k * 4 + b, d, x, 76); s.n('p', k * 4 + b, d, x + 12, 46)
    for i in range(s.beats): s.n('s', i + .5, .1, 37 if i % 2 else 76, 46)
    s.n('st', 0, 7, (53, 60, 65, 69, 77), 78); s.n('h', 0, 6, (53, 60), 78); s.n('be', 0, 2, 49, 72)

    s = st('sonntag_walzer', (31, 0), (33, 's1', -.05), 116, 3, lufs=-24, hall=.34)                 # Alle lieben Frau Sonntag: süß, ein Ton immer daneben
    h = 'Es Es Gm As B7 B7 Es Es+'.split(); s.spur('o', 'spieluhr', 86, .2); s.spur('a', 'akkordeon', 62, -.25); s.spur('z', 'zupf', 92, .05); s.spur('v', 'geige', 74, .3); s.spur('s', 'leise_streicher', 70)
    s.bass('z', h, 3, ((0, .4, 0, 1),), 80); s.nach('a', h, 63, (1, 2), .5, 50); s.flaeche('s', h, 63, 42)
    for k in range(0, s.takte, 8):
        for b, d, x in ((0, 1.9, 79), (2, .9, 77), (3, 1.9, 75), (5, .9, 74), (6, .9, 75), (7, .9, 77), (8, .9, 79), (9, 2.8, 84), (12, 1.9, 80), (14, .9, 79), (15, 1.9, 77), (17, .9, 74), (18, 2.8, 75), (21, 2.8, 71)): s.n('o', k * 3 + b, d, x + 12, 68); s.n('v', k * 3 + b, d * 1.02, x, 50)

    s = st('unter_der_lampe', (33, 's1', -.05), (35, 0), 76, lufs=-26, hall=.42, raum='halle'); s.spur('c', 'celesta', 90, .2); s.spur('t', 'tremolo', 72); s.spur('k', 'kontrabass', 90)
    a = u.am(33, 's1'); d = (u.am(33, 'ende') - a + .25) / 3; [s.ns('c', a + i * d - s.a, .8, (x, x + 6), 66 + 6 * i) for i, x in enumerate((75, 76, 77))]; s.n('t', 0, s.beat(34, 'ausgemacht', .1), (63, 64), 48); s.n('k', s.beat(33, 'Lampe'), 3, 27, 74)

    s = st('pruefung', (35, 0), (37, 'nichts', -.06), 112, lufs=-22, hall=.34, raum='halle', hart=True)    # Zirkus der Erwartung, bricht vor „nichts“ ab
    h = 'F C/E Dm B Gm C C C'.split(); s.spur('b', 'tuba', 92, .2); s.spur('k', 'kontrabass', 100); s.spur('h', 'horn', 88, -.25); s.spur('t', 'trompete', 74, .25); s.spur('z', 'zupf', 96, -.2); s.spur('w', 'schlag', 90, .1); s.spur('s', 'tremolo', 90)
    q = s.takt(37); [s.n('t', b, d, x, 82) for b, d, x in ((0, .4, 65), (.5, .4, 65), (.75, .3, 65), (1, .9, 69), (2, .9, 72), (3, 1.6, 77))]; s.n('h', 0, 4, (53, 57, 60), 76); s.bass('k', h, 3, HMTA, 86, 0, q); s.bass('b', h, 3, ((0, .4, 0, 1),), 66, 0, q); s.nach('z', h, 65, (1, 2, 3), .2, 66, 0, q); x = s.beat(37, 's1')
    s.n('s', q * 4, s.beats - q * 4, (60, 64, 67, 70), 72); s.schwellen('s', (q * 4, .3), (s.beats, 1)); [s.n('w', b, .1, 38, 30 + 62 * (b - q * 4) / max(1, s.beats - q * 4), 0) for b in np.arange(q * 4, s.beats, .125)]; s.akzent('k', 36, 'Niesen', .1, (36, 48), .4, 96)

    s = st('huesteln', (39, 0), (40, 0), 100, lufs=-26, hall=.2, raum='zimmer'); s.spur('f', 'fagott', 104, .2); s.akzent('f', 39, 'sagte', .0, 46, .22, 84); s.akzent('f', 39, 'sagte', .28, 45, .22, 80); s.akzent('f', 39, 'Kerze', .45, 41, .6, 88)

    s = st('gelaechter', (40, 0), (42, 0), 152, lufs=-22, hall=.24)                                     # schadenfroher Marsch, der Wolf wedelt mit
    h = 'F F C7 F'.split(); s.spur('t', 'tuba', 108, .2); s.spur('p', 'posaune', 84, -.2); s.spur('x', 'xylo', 84, .35); s.spur('k', 'klarinette', 92, -.35); s.spur('g', 'schlag', 88); q = s.takt(41); s.bass('t', h, 3, HMTA, 92); s.nach('p', h, 57, (1, 3), .2, 62, 0, q)
    for k in range(0, q, 2):
        for b, d, x in ((0, .3, 84), (.5, .3, 83), (1, .3, 82), (1.5, .3, 81), (2, .7, 77), (3, .7, 81), (4, .3, 79), (4.5, .3, 78), (5, .3, 77), (5.5, .3, 76), (6, 1.2, 72)): s.n('k', k * 4 + b, d, x, 80); s.n('x', k * 4 + b, .2, x, 62)
    [s.n('g', b, .2, 36 if b % 2 == 0 else 38, 62) for b in range(q * 4)]; [s.n('k', q * 4 + b, d, x, 70) for b, d, x in ((1, .6, 65), (2, .6, 69), (3, .6, 72), (4, 1.6, 77), (6, .5, 76), (7, 1, 72))]

    s = st('dunkler', (42, 0), (43, 0), 60, lufs=-24, hall=.5, raum='halle'); s.spur('t', 'tremolo', 92); s.spur('k', 'kontrabass', 110); s.spur('u', 'uh', 80); s.spur('o', 'spieluhr', 80, .2)
    s.n('k', 0, s.beats, (27, 39), 74); s.n('t', s.beat(42, 's1'), 9, (58, 63, 64), 60); s.schwellen('t', (0, .3), (s.beats, 1)); q = s.beat(42, 's2'); s.n('u', q, 5, (51, 58, 62, 64), 72); s.klangflaeche((27, 39), q, None, .09, 300, .5, 1.5); [s.n('o', i * 1., .8, x, 56) for i, x in enumerate((91, 89, 87))]; s.akzent('k', 42, 'dunkler', 0, (26, 38), 2.5, 108)

    # =================================================== 4 · Nicht auffallen (43–50)
    s = st('gustav', (43, 0), (45, 0), 108, lufs=-24, hall=.2, raum='zimmer')                         # gemütlich und knapp daneben
    h = 'G Em C D'.split(); s.spur('a', 'akkordeon', 70, -.25); s.spur('g', 'gitarre', 94, .2); s.spur('b', 'kbass', 100); s.spur('k', 'klarinette', 86, .3); s.spur('p', 'schlag', 64, .1); s.bass('b', h, 3, HMTA, 88); s.nach('g', h, 62, (1, 3), .35, 64); s.flaeche('a', h, 64, 38)
    for k in range(0, s.takte, 4):
        for b, d, x in ((0, .7, 74), (1, .4, 71), (1.5, .4, 74), (2, 1.6, 79), (4, .7, 78), (5, .4, 76), (5.5, .4, 74), (6, 1.6, 76), (8, .4, 76), (8.5, .4, 78), (9, .7, 79), (10, .7, 76), (11, .7, 72), (12, .7, 74), (13, .4, 72), (13.5, .4, 71), (14, 1.3, 69)): s.n('k', k * 4 + b, d, x, 68)
    s.pause(43, 'Kerzen', -.05, (43, 's3', -.05)); s.pause(43, 'ende', -.15, (44, 0, .1)); s.pause(44, 'mittel', -.1, (44, 'bis', 1))

    s = st('montag', (45, 0), (47, 0), 138, lufs=-23, hall=.22)                                        # Bär und Krähen
    h = 'C C F G C Am Dm G'.split(); s.spur('t', 'tuba', 104, .15); s.spur('z', 'zupf', 100, -.2); s.spur('f', 'fagott', 96, .3); s.spur('p', 'piccolo', 72, -.35); s.spur('x', 'xylo', 72, .35); s.spur('g', 'schlag', 76); q = s.takt(46); s.bass('t', h, 3, HMTA, 88, 0, q); s.bass('z', h, 3, PIZZ, 82, q); s.nach('z', h, 65, (1, 3), .2, 62)
    for k in range(0, q, 2): [s.n('f', k * 4 + b, d, x, 84) for b, d, x in ((0, .7, 48), (1, .7, 52), (2, .7, 55), (3, .35, 53), (3.5, .35, 52), (4, .7, 50), (5, .7, 47), (6, 1.5, 48))]
    for k in range(q, s.takte, 2): [(s.n('p', k * 4 + b, d, x, 62), s.n('x', k * 4 + b, .2, x - 12, 56)) for b, d, x in ((0, .2, 84), (.5, .2, 86), (1, .2, 88), (1.5, .2, 91), (2, .7, 88), (3, .2, 86), (3.5, .2, 88), (4, .2, 86), (4.5, .2, 84), (5, .2, 83), (5.5, .2, 81), (6, 1, 79))]
    s.pause(45, 's1', -.12, (45, 's1', .12)); s.akzent('t', 45, 'Rücken', .1, (36, 43), .8, 100)

    s = st('mittwoch', (47, 0), (48, 0, -.1), 150, lufs=-22, hall=.26, hart=True); s.spur('c', 'cello', 104, .2); s.spur('k', 'kontrabass', 112); s.spur('t', 'tremolo', 88, -.2); s.spur('b', 'blech', 88); s.spur('g', 'schlag', 92)      # Zitat der Jagd, läuft ins Leere
    [(s.n('k', i / 2, .25, x, 92 if i % 4 == 0 else 72), s.n('c', i / 2, .25, x + 12, 84 if i % 4 == 0 else 64)) for i in range(s.beats * 2) for x in ((38, 38, 41, 38, 44, 43, 41, 37)[i % 8],)]; s.n('t', 0, s.beats, (62, 65), 62); s.schwellen('t', (0, .2), (s.beats, 1)); s.akzent('b', 47, 'Fass', 0, (50, 57, 62), .35, 92); s.akzent('b', 47, 'FASS', 0, (51, 58, 63), .5, 106); s.akzent('g', 47, 'FASS', 0, 49, .5, 88); s.pause(47, 'FASS', .55, (47, 'bis', 1))

    s = st('schlaflied', (48, 0), (50, 's1', -.1), 84, 3, lufs=-25, hall=.28); h = 'F B C F'.split(); s.spur('g', 'gitarre', 92, -.2); s.spur('o', 'spieluhr', 72, .25); s.spur('f', 'fagott', 92, .2); s.spur('v', 'geige', 82, .3); s.brechung('g', h, 62, (0, 1, 2, 3, 2, 1), .5, 1, 58); [s.n('o', k * 3 + b, d, x, 56) for k in range(0, s.takte - 3, 4) for b, d, x in ((0, 1.9, 84), (2, .9, 81), (3, 2.7, 82), (6, 1.9, 79), (8, .9, 76), (9, 2.7, 77))]
    q = u.am(49, 's1') - s.a; [s.ns('v', q + a, d, x, 74) for a, d, x in ((.1, .5, 77), (.62, .45, 76), (1.1, .45, 74), (1.58, 1.1, 73))]; s.pause(50, 's0', -.3, (50, 0, .1))

    s = st('pia_schreibt', (50, 's1', -.08), (51, 0), 84, lufs=-25, hall=.4, raum='halle'); s.spur('v', 'vibra', 92, .25); s.spur('b', 'kbass', 96); s.spur('t', 'tremolo', 70); s.n('b', 0, 3, 38, 84); [s.n('v', i * .5, 1.5, x, 64) for i, x in enumerate((74, 77, 80))]; s.n('t', 0, s.beats, (62, 68), 44)

    # =================================================== 5 · Der Speisesaal (51–63)
    s = st('tueren', (51, 0), (53, 's1', -.05), 69, lufs=-24, hall=.5, raum='halle')                     # Nachts. Das Motiv steckt im Bass
    h = 'Dm Dm Es/D Dm B A'.split(); s.spur('h', 'harfe', 92, .3); s.spur('k', 'kontrabass', 112, .1); s.spur('c', 'cello', 92, -.15); s.spur('t', 'tremolo', 66, -.3); s.spur('e', 'celesta', 78, .35); s.spur('u', 'uh', 62)
    s.brechung('h', h, 65, (0, 1, 3, 2, 4, 3, 1, 2), .5, 1, 50); s.flaeche('t', h, 69, 42); s.flaeche('u', h, 62, 42); k = 0
    while k + 6 < s.beats: [(s.n('k', k + b, d, 38 + x, 86), s.n('c', k + b, d, 50 + x, 62)) for b, d, x in ((1, .8, -5), (2, .8, 0), (3, .8, 2), (4, 3.6, 3))]; k += 8
    s.akzent('e', 51, 's2', .1, (86, 87), 1, 52)

    s = st('nase', (54, 0), (55, 0, -.1), 72, lufs=-25, hall=.45, raum='halle', hart=True); h = 'B F/A Gm C'.split(); s.spur('o', 'spieluhr', 80, .2); s.spur('s', 'leise_streicher', 84); s.spur('c', 'cello', 90, -.2); s.flaeche('s', h, 64, 52); [s.n('o', b, 1.2, x, 58) for b, x in ((1, 77), (2, 82), (3, 84), (4, 86))]; s.n('c', s.beat(54, 's1'), 3.5, 53, 64)

    s = st('pia', (56, 0), (59, 0), 116, lufs=-24, hall=.24)                                              # Schleichmusik zu zweit
    h = 'Dm Dm Gm A Dm B Gm A'.split(); s.spur('b', 'kbass', 110); s.spur('v', 'vibra', 84, .3); s.spur('z', 'zupf', 92, -.25); s.spur('k', 'klarinette', 84, -.3); s.spur('p', 'piccolo', 60, .4); s.spur('s', 'schlag', 64, .2)
    s.bass('b', h, 3, ((0, .6, 0, 1), (1.5, .3, 7, .7), (2, .6, 12, .9), (3, .5, 7, .8), (3.5, .3, 3, .7)), 86); s.nach('v', h, 65, (1, 2.5), .5, 54); [s.n('s', b + .5, .1, 37, 38) for b in range(s.beats)]
    for k in range(0, s.takte, 4): [s.n('k', k * 4 + b, d, x, 62) for b, d, x in ((2, .3, 69), (2.5, .3, 70), (3, .3, 69), (4, .9, 74), (6, .3, 72), (6.5, .3, 70), (7, .8, 69), (10, .3, 67), (10.5, .3, 69), (11, .3, 70), (12, 1.4, 73))]
    s.pause(57, 'Doch', -.15, (57, 'bis')); q = u.am(58, 's1') - s.a; [s.ns('p', q + i * .11, .08, x, 58) for i, x in enumerate((86, 88, 89, 93, 89, 88, 86, 82))]

    s = st('unten', (59, 0), (62, 0), 66, lufs=-25, hall=.5, raum='halle'); s.spur('t', 'tremolo', 80); s.spur('k', 'kontrabass', 110); s.spur('v', 'vibra', 84, .25); s.spur('c', 'cello', 88, -.2); s.n('t', 0, s.beat(61, 'Dachte'), (62, 65), 48); s.akzent('v', 59, 'ende', -.3, (69, 74, 77), 2, 58); s.akzent('v', 60, 'Unten', 0, (68, 74, 77), 2.5, 62)
    q = u.am(61, 'Dachte', -.12) - s.a; [s.ns('c', q + i * .24, .3, 50 - i * 2, 78) for i in range(6)]; [s.ns('k', q + i * .24, .3, 50 - i * 2 - 12, 90) for i in range(6)]; s.ns('k', q + 1.5, 2., 26, 100); s.klangflaeche((26, 38), s.beat(60, 'Unten'), None, .08, 260, 1.5, 1.)

    s = st('licht_an', (62, 'Licht', .05), (64, 0), 92, 3, lufs=-23, hall=.36, raum='halle')                # Frau Sonntag: derselbe Walzer, verrutscht
    s.spur('b', 'blech', 84); s.spur('p', 'pauke', 100); s.spur('o', 'spieluhr', 92, .2, -14); s.spur('a', 'akkordeon', 60, -.3, 9); s.spur('t', 'tremolo', 74); s.spur('k', 'kontrabass', 108); s.ns('b', 0, .5, (50, 51, 57, 62), 92); s.ns('p', 0, 1, 38, 104); q = s.takt(63); h = 'Es Es+ Es Es+'.split(); s.nach('a', h, 63, (1, 2), .5, 46, q); [s.n('o', q * 3 + b, d, x, 70) for b, d, x in ((0, 1.9, 91), (2, .9, 89), (3, 1.9, 87), (5, .9, 86), (6, .9, 87), (7, .9, 89), (8, .9, 91), (9, 3, 95), (12, 2, 92), (14, 1, 91), (15, 3, 88))]; x = s.beat(63, 'Nachtlicht', -.2); s.n('t', x, s.beats - x, (51, 52, 57), 70); s.schwellen('t', (x, .3), (s.beats, 1)); s.n('k', s.beat(63, 'ende', .05), 4, (27, 39), 112)

    # =================================================== 6 · Das Lichterfest (64–83)
    s = st('plakat', (64, 0), (65, 0), 100, lufs=-25, hall=.24); h = 'Dm Dm A A'.split(); s.spur('z', 'zupf', 100, -.2); s.spur('f', 'fagott', 92, .25); s.bass('z', h, 3, PIZZ, 78); [s.n('f', k * 4 + b, d, x, 70) for k in range(0, s.takte, 2) for b, d, x in ((1, .4, 57), (1.5, .4, 62), (2, .4, 64), (2.5, 1.9, 65), (5, .4, 64), (5.5, .4, 62), (6, 1.4, 61))]; s.akzent('z', 64, 's3', .0, (45, 57, 61), .3, 96); s.pause(64, 's3', -.14, (64, 's3', -.02))

    s = st('zuckerwatte', (65, 0), (67, 0), 176, 3, lufs=-23, hall=.24, raum='aussen')                    # Jahrmarkt, Drehorgel
    h = 'F F C7 C7 C7 C7 F F B B F Dm Gm C7 F F'.split(); s.spur('a', 'akkordeon', 92, -.3); s.spur('p', 'piccolo', 72, .3); s.spur('g', 'glock', 70, .4); s.spur('t', 'tuba', 96, .1); s.spur('s', 'schlag', 70); s.bass('t', h, 3, ((0, .7, 0, 1),), 86); s.nach('a', h, 65, (1, 2), .4, 60); [s.n('s', b, .1, 81 if b % 3 == 0 else 54, 40) for b in range(s.beats)]
    for k in range(0, s.takte, 16): [(s.n('p', k * 3 + b, d, x, 62), s.n('a', k * 3 + b, d, x - 12, 66), s.n('g', k * 3 + b, d, x, 46)) for b, d, x in ((0, .9, 84), (1, .9, 81), (2, .9, 77), (3, 2.6, 81), (6, .9, 82), (7, .9, 79), (8, .9, 76), (9, 2.6, 79), (12, .9, 79), (13, .9, 81), (14, .9, 82), (15, 1.8, 84), (17, .9, 82), (18, 2.6, 81), (24, .9, 86), (25, .9, 82), (26, .9, 86), (27, 2.6, 86), (30, .9, 84), (31, .9, 81), (32, .9, 84), (33, 2.6, 81), (36, .9, 79), (37, .9, 82), (38, .9, 81), (39, .9, 79), (40, .9, 76), (41, .9, 72), (42, 3.4, 77))]
    s.pause(65, 'Ja', -.18, (65, 'Aber', -.12)); s.pause(66, 's3', -.15, (66, 'bis', 1))

    s = st('viertausend', (67, 0), (68, 0), 100, lufs=-20, hall=.4, raum='aussen'); s.spur('s', 'streicher', 100); s.spur('h', 'horn', 100, -.2); s.spur('p', 'pauke', 104); s.spur('g', 'schlag', 90); s.n('s', 0, s.beats, (45, 57, 64, 69, 73, 76), 84); s.n('h', 0, s.beats, (57, 64), 84); s.n('p', 0, 1, 45, 104); s.n('g', 0, 2, 49, 80)
    s = st('bitte', (68, 0), (69, 0), 60, lufs=-27, hall=.4); s.spur('k', 'klavier', 92, -.1); s.spur('c', 'cello', 92, .2); [s.n('k', b, 2, x, 52) for b, x in ((0, (53, 62)), (1.5, 65), (2, 69), (3, 67))]; s.zeichen('c', 68, 'Bitte', -.1, (57, 62, 64, 65), .34, 1.8, 62)

    s = st('aufdrehen', (69, 0), (71, 0), 120, lufs=-22, hall=.34, raum='aussen')                          # Kurbel: jede Umdrehung ein Halbton
    s.spur('c', 'cello', 104, .2); s.spur('k', 'kontrabass', 112); s.spur('t', 'tremolo', 92, -.2); s.spur('p', 'pauke', 100); s.spur('b', 'posaune', 88, .3); n = s.takte
    for k in range(n): x = 38 + min(k, 9); [(s.n('c', k * 4 + i / 2, .25, x + 12 + (0, 0, 3, 0, 6, 0, 3, 0)[i], 64 + 4 * k), s.n('k', k * 4 + i / 2, .25, x, 70 + 4 * k)) for i in range(8)]; s.n('t', k * 4, 4.1, (x + 24, x + 27, x + 30), 56 + 4 * k); s.n('p', k * 4, .5, x, 66 + 5 * k)
    s.schwellen('t', (0, .3), (s.beats, 1)); s.n('b', s.beat(70), 4, (41, 48), 78); s.n('b', s.beat(70, 's1'), 4, (43, 50), 84)

    s = st('so_gross', (71, 0), (72, 0), 60, lufs=-18, hall=.4, raum='aussen', klang_aus=2)                  # drei Stufen, jedes Mal größer, dann leer
    for n, p, l, o in (('p', 'posaune', 108, .3), ('h', 'horn', 108, -.25), ('t', 'tuba', 112, .1), ('s', 'streicher', 104, 0), ('pk', 'pauke', 116, 0), ('g', 'schlag', 104, 0), ('u', 'chor', 92, 0), ('e', 'spieluhr', 84, .2)): s.spur(n, p, l, o)
    for i, x in enumerate((38, 41, 45)):
        a, b = u.am(71, 's%d' % i) - s.a, u.am(71, 's%d' % (i + 1)) - s.a; d = max(.3, b - a - .03); v = 84 + 12 * i; s.ns('p', a, d, (x, x + 7, x + 12), v); s.ns('t', a, d, x - 12, v); s.ns('h', a, d, (x + 12, x + 15, x + 19), v); s.ns('s', a, d, (x + 12, x + 19, x + 24, x + 27, x + 31), v - 6); s.ns('pk', a, .8, 41 if x == 41 else x, v + 8); s.ns('g', a, 1, 36, v)
        if i == 2: s.ns('u', a, d, (57, 60, 64, 69, 72), 96); s.ns('g', a, 2, 49, 100)
    q = u.am(71, 's3') - s.a; s.ns('t', q, 4, 26, 74); s.ns('s', q, 5, (38, 39), 40); [s.ns('e', q + .9 + i * .62, .6, x, 58) for i, x in enumerate((81, 86, 88, 89))]
    s = st('brutus', (72, 0), (73, 0), 60, lufs=-29, hall=.5, raum='aussen', klang_aus=1.2); s.spur('v', 'geige', 86, .1); s.spur('s', 'leise_streicher', 70); s.n('v', 0, s.beats, 81, 44); s.n('s', .5, s.beats, (62, 65), 36)

    s = st('sprung', (73, 0), (74, 's1', .05), 156, lufs=-19, hall=.3, raum='aussen')                       # Sog
    for n, p, l, o in (('k', 'kontrabass', 116, .1), ('c', 'cello', 110, .3), ('t', 'tremolo', 96, -.3), ('b', 'posaune', 104, .25), ('h', 'horn', 104, -.25), ('p', 'pauke', 112, 0), ('g', 'schlag', 100, 0), ('o', 'spieluhr', 92, .1), ('s', 'leise_streicher', 80, 0)): s.spur(n, p, l, o)
    q = int(s.beat(74)); [(s.n('k', i / 2, .25, x, 100 if i % 4 == 0 else 80), s.n('c', i / 2, .25, x + 12, 94 if i % 4 == 0 else 74)) for i in range(q * 2) for x in ((38, 38, 41, 38, 44, 43, 41, 37)[i % 8] + (i // 16),)]; s.n('t', 0, q, (62, 65, 68, 74), 84); s.schwellen('t', (0, .4), (q, 1), (s.beats, 1)); [s.akzent(a, 73, w, 0, x, 1., 104) for a, x in (('b', (50, 53, 56)), ('h', (62, 65, 68))) for w in ('gesprungen', 'Auf')]; [s.n('g', b, .3, 36, 86) for b in range(0, q, 2)]; s.akzent('p', 73, 'Pia', 0, 38, 1, 118)
    a = u.am(74) - s.a; [s.ns('o', a + .1 + i * .36, .4 if i < 3 else 1.6, x, 72) for i, x in enumerate((81, 86, 88, 90))]; s.ns('s', a, u.am(74, 's1') - u.am(74), (50, 57, 62, 66), 48)
    s = st('spalt', (74, 's1', .05), (74, 'ende', .35), 60, lufs=-21, hall=.4, raum='weite', hart=True)        # alles wird eingesogen, hart auf null
    s.spur('t', 'tremolo', 100); s.spur('u', 'chor', 96); s.spur('k', 'kontrabass', 112); s.n('t', 0, s.beats + 1, (50, 57, 63, 64, 69), 82); s.n('u', 0, s.beats + 1, (50, 57, 62, 63), 84); s.n('k', 0, s.beats + 1, (26, 38), 100); [s.schwellen(a, (0, .12), (s.beats * .6, .45), (s.beats, 1)) for a in 'tuk']; s.klangflaeche((38, 50, 57), 0, None, .08, 1500, s.b - s.a, .1)

    # 75: nichts. 76–78: die angehaltene Welt
    s = st('angehalten', (76, 0), (78, 0), 50, lufs=-23, hall=.6, raum='weite', klang_aus=4); h = 'D G/D D Hm G D/Fis'.split(); s.spur('u', 'uh', 84); s.spur('s', 'leise_streicher', 84); s.spur('c', 'celesta', 86, .35); s.spur('v', 'vibra', 76, -.35); s.spur('o', 'spieluhr', 70, .1); q = s.takt(77)
    s.klangflaeche((38, 50, 57, 62, 69), 0, None, .07, 2200, 1.8, 3.); s.flaeche('u', h, 66, 50, 0, None); s.flaeche('s', h, 62, 46, q); s.schwellen('u', (0, .25), (4, .6), (s.beats, 1)); r = zufall('tropfen'); [s.n('c' if i % 2 else 'v', b + r.uniform(0, .4), 2, r.choice((74, 76, 78, 81, 86, 88, 90)), 44) for i, b in enumerate(np.arange(.5, s.beats - 1, .8))]
    s = st('verbeugung', (78, 0), (80, 0), 56, lufs=-17, hall=.6, raum='weite', klang_aus=3.5)                 # Viertausend Schatten: das Nachtthema ganz groß, langsam
    for n, p, l, o in (('u', 'chor', 104, 0), ('s', 'streicher', 104, 0), ('h', 'horn', 108, -.2), ('p', 'posaune', 92, .25), ('t', 'tuba', 104, 0), ('pk', 'pauke', 104, 0), ('ha', 'harfe', 92, .3)): s.spur(n, p, l, o)
    s.n('u', 0, s.beats, (62, 66, 69, 74), 84); s.n('s', 0, s.beats, (50, 57, 62, 66, 69, 78), 84); s.n('t', 0, s.beats, 26, 92); s.n('p', 0, s.beats, (50, 57), 76); s.n('pk', 0, 2, 38, 96); [s.ns('h', i * .42 + .1, .4 if i < 3 else 2.4, x, 96) for i, x in enumerate((57, 62, 64, 66))]; [s.n('ha', .1 * i, 2, x, 72) for i, x in enumerate((50, 57, 62, 66, 69, 74, 78, 81))]

    s = st('kippen', (81, 0), (83, 0), 60, lufs=-23, hall=.46, raum='aussen', klang_aus=1.5)
    s.spur('t', 'tremolo', 92); s.spur('k', 'kontrabass', 112); s.spur('o', 'spieluhr', 78, .2, -18); s.spur('b', 'posaune', 92, .2); s.n('k', 0, s.beats, (27, 39), 74); s.n('t', s.beat(81, 's1'), s.beats, (51, 58, 62), 62); s.schwellen('t', (0, .2), (s.beats, 1)); q = u.am(81, 's1') - s.a; [s.ns('o', q + .2 + i * .5, .7, x, 58) for i, x in enumerate((91, 89, 87, 86))]; s.akzent('b', 82, 'keinen', 0, (39, 46, 52), 2, 96); s.akzent('k', 82, 'keinen', 0, (26, 38), 2, 116)
    s = st('alarm', (83, 0), (84, 0), 60, lufs=-18, hall=.46, raum='aussen', klang_aus=2.2)                     # Idas Zeichen als Alarm
    for n, p, l, o in (('t', 'tremolo', 96, -.2), ('g', 'glocken', 116, .1), ('h', 'horn', 112, -.25), ('p', 'posaune', 104, .25), ('k', 'kontrabass', 112, 0), ('tr', 'trompete', 96, .2), ('e', 'schlag', 104, 0), ('pk', 'pauke', 110, 0)): s.spur(n, p, l, o)
    q = s.beat(83, 's1'); s.n('t', 0, s.beats, (50, 57, 62, 63), 62); s.schwellen('t', (0, .3), (s.beats, 1)); [s.zeichen(a, 83, 's1', 0, x, vel=v, lang=2.2) for a, x, v in (('g', (69, 74, 76, 77), 108), ('h', ((57, 69), (62, 74), (64, 76), (65, 70, 77)), 104), ('tr', (69, 74, 76, 77), 88), ('p', (45, 50, 52, (46, 53)), 98), ('pk', (45, 38, 40, 46), 108), ('k', (33, 38, 40, 34), 108))]; s.ns('e', u.am(83, 's1') - s.a + 3.4 * .34, 2, (49, 36), 108)

    # =================================================== 7 · Der Eisberg (84–95)
    s = st('leeres_bett', (84, 0), (86, 0), 66, lufs=-26, hall=.36); s.spur('k', 'klavier', 88); s.spur('t', 'tremolo', 78, -.2); s.spur('p', 'piccolo', 52, .3); s.spur('b', 'kontrabass', 104); s.n('k', 0, 4, (50, 57, 65), 54); s.n('k', s.beat(84, 's1'), 3, (62, 68), 52); s.n('t', s.beat(84, 's1'), s.beats, (62, 68), 54); s.schwellen('t', (0, .2), (s.beats, 1)); s.n('b', s.beat(84, 's2'), 3, 38, 88)
    s = st('durch_den_regen', (86, 0), (87, 's1', .0), 162, lufs=-20, hall=.3, raum='aussen')                   # Verfolgung
    h = 'Dm Dm B C Dm Gm B A'.split(); s.spur('s', 'streicher', 104, -.2); s.spur('c', 'cello', 108, .25); s.spur('k', 'kontrabass', 112); s.spur('h', 'horn', 104, -.3); s.spur('g', 'schlag', 96); s.spur('p', 'pauke', 100)
    s.brechung('s', h, 62, (0, 1, 2, 1, 3, 2, 1, 2), .5, .3, 72); s.brechung('c', h, 50, (0, 0, 1, 0, 2, 0, 1, 0), .5, .3, 76); s.bass('k', h, 3, ((0, .8, 0, 1), (1.5, .4, 0, .8), (3, .7, 0, .9)), 92); [s.n('g', k * 4 + b, .2, x, v) for k in range(s.takte) for b, x, v in ((0, 36, 92), (1.5, 36, 70), (2, 38, 62), (3, 36, 78), (3.5, 38, 50))]; s.thema('h', 'D', MOLL, 4, 92, 0)
    s = st('spalt_im_stein', (87, 's1', .0), (88, 0), 60, lufs=-24, hall=.55, raum='weite'); s.spur('v', 'vibra', 84, .2); s.spur('u', 'uh', 84); s.spur('c', 'celesta', 84, -.3); s.spur('k', 'kontrabass', 104); s.akzent('v', 87, 'Eine Maus', 0, (86, 89), .5, 62); q = s.beat(87, 's3') if len(u.e[87]['saetze']) > 3 else s.beat(87, 'Und die Nacht'); s.n('u', q, 5, (50, 57, 62, 65), 72); s.n('k', q, 5, (26, 38), 86); [s.n('c', q + .3 + i * .22, 1.5, x, 58) for i, x in enumerate((81, 86, 88, 89, 93))]; s.klangflaeche((38, 50, 57), q, None, .07, 1500, .8, 2)
    s = st('abstieg', (88, 0), (90, 'Kino', -.25), 92, lufs=-22, hall=.5, raum='mine')                          # die Treppe: alles sinkt
    s.spur('z', 'zupf', 104, .2); s.spur('c', 'cello', 108, -.2); s.spur('k', 'kontrabass', 116); s.spur('h', 'harfe', 88, .35); s.spur('p', 'posaune', 92); h = 'Dm Dm/C B A Gm Gm/F Es A'.split(); s.bass('k', h, 3, vel=86); s.bass('c', h, 4, ((0, .9, 0, 1), (1, .9, -2, .8), (2, .9, -3, .85), (3, .9, -5, .8)), 74); s.brechung('h', h, 72, (5, 4, 3, 2, 4, 3, 2, 1), .5, .7, 50); [s.n('z', b, .2, 62 - (b % 12), 66) for b in range(s.beats)]; s.akzent('p', 88, 'Eisberg', .0, (26, 38, 45), 2.2, 96)

    s = st('kino', (90, 'Kino', -.25), (93, 0), 72, 3, lufs=-24, hall=.5, raum='kino')                             # verstimmte Spieluhr: Idas Thema, krank
    s.spur('o', 'spieluhr', 104, -.35, -22); s.spur('p', 'spieluhr', 92, .35, 24); s.spur('a', 'akkordeon', 56, .1, -12); s.spur('k', 'kontrabass', 106); s.spur('u', 'uh', 76); h = 'Dm Dm Gm A B Gm A A'.split(); s.bass('k', h, 3, ((0, 2.9, 0, 1),), 74); s.flaeche('u', h, 62, 46); s.nach('a', h, 62, (1, 2), .6, 40)
    for k in range(0, s.takte, 8): [(s.n('o', k * 3 + b, d, x, 72), s.n('p', k * 3 + b + .07, d, x - 12, 60)) for b, d, x in ((0, .9, 81), (1, .9, 86), (2, .9, 88), (3, 2.8, 89), (6, .9, 86), (7, .9, 88), (8, .9, 89), (9, 2.8, 93), (12, .9, 94), (13, .9, 93), (14, .9, 89), (15, 2.8, 91), (18, .9, 89), (19, .9, 88), (20, .9, 85), (21, 2.8, 88))]
    s = st('vorrat', (93, 0), (95, 0), 60, lufs=-25, hall=.5, raum='kino'); s.spur('k', 'kontrabass', 112); s.spur('t', 'tremolo', 88); s.spur('c', 'cello', 92, .2); s.spur('v', 'klavier', 92); s.n('k', 0, s.beats, (31, 38), 72); s.n('t', s.beat(93, 's1'), s.beats, (55, 58, 61), 58); [s.akzent('v', 94, w, 0, x, 1.5, 74) for w, x in (('Pia', (50, 57)), ('Konrad', (48, 55)))]; s.akzent('c', 94, 's2', 0, (45, 52, 58), 2.2, 74); s.schwellen('t', (0, .2), (s.beat(94, 's2'), .9), (s.beats, .2))
    s = st('schau_ins_licht', (95, 0), (96, 0), 88, 3, lufs=-25, hall=.5, raum='kino'); s.spur('o', 'spieluhr', 100, .2, -14); s.spur('t', 'tremolo', 88); [s.n('o', b, d, x, 72) for b, d, x in ((0, 1.9, 91), (2, .9, 89), (3, 1.9, 87), (5, .9, 86), (6, 3, 87))]; q = s.beat(95, 'Schau', -.1); s.n('t', q, s.beats, (51, 57, 58), 62); s.pause(95, 'ende', -.05, (95, 'bis', 1))

    # =================================================== 8 · Das Licht, das nie ausgeht (96–103)
    s = st('gluehwurm', (96, 0), (98, 0), 62, lufs=-22, hall=.5, raum='kino', klang_aus=3); h = s.ziel('D Hm G A'.split(), ((97, 'war meine', 1.0), 'D'), ((97, 'bis', -.1), 'D'), ((96, 'Glühwürmchen', 1.2), 'D')); s.spur('c', 'celesta', 92, .3); s.spur('s', 'streicher', 92); s.spur('v', 'cello', 104, -.2); s.spur('k', 'kontrabass', 100); s.spur('h', 'horn', 84, .2); s.spur('o', 'spieluhr', 84); q = s.takt(97); s.brechung('c', h, 77, (0, 1, 2, 3, 2, 1, 2, 1), .5, 1, 50, 0, q); s.flaeche('s', h, 62, 56); s.bass('k', h, 3, vel=62); s.schwellen('s', (0, .25), (s.beat(97, 'meine'), 1), (s.beats, .7))
    s.zeichen('o', 96, 'Glühwürmchen', .1, (81, 86, 88, 90), .3, 2, 70); [s.zeichen(a, 97, 'war meine', -.2, x, .34, 3.2, v) for a, x, v in (('v', (57, 62, 64, 66), 92), ('h', (57, 62, 64, 66), 74), ('o', (81, 86, 88, 90), 74))]

    s = st('bergwerk', (98, 0), (99, 'Nichts', -.05), 56, lufs=-25, hall=.6, raum='mine', hart=True); h = 'Es Gm As Gm'.split(); s.spur('o', 'spieluhr', 92, .15); s.spur('c', 'cello', 100, -.2); s.spur('k', 'kontrabass', 106); s.spur('p', 'pauke', 104); s.spur('t', 'tremolo', 76); [s.n('o', b, d, x, 60) for b, d, x in ((0, 1, 79), (1, .5, 77), (1.5, 1.5, 75))]; q = u.am(98, 's1', .2) - s.a; s.ns('p', q, 1.5, 39, 112); s.ns('k', q, 4, 27, 106); s.ns('t', q + .3, u.am(99, 'Nichts') - s.a - q, (50, 51), 50); s.ns('c', q + 1.2, 2.5, 51, 66); s.ns('c', q + 3.7, 2.5, 50, 62)
    s = st('hand_gehalten', (99, 's2', -.05), (100, 0), 50, lufs=-28, hall=.6, raum='weite'); s.spur('c', 'celesta', 88); s.spur('u', 'uh', 72); s.zeichen('c', 99, 'mir die', 0, (69, 74, 76, 77), .38, 2.5, 56); s.n('u', s.beat(99, 'Hand', -.2), 4, (57, 62, 65), 46)
    s = st('licht_fuer_alle', (100, 0), (101, 0), 108, 3, lufs=-20, hall=.44, raum='kino'); h = 'Es Es Gm As B7 B7 Es Es+'.split(); s.spur('o', 'spieluhr', 84, .25); s.spur('s', 'streicher', 100); s.spur('z', 'zupf', 96); s.spur('h', 'horn', 92, -.2); s.spur('g', 'geige', 84, .2); s.spur('k', 'kontrabass', 100); s.flaeche('s', h, 64, 62); s.bass('k', h, 3, ((0, 1, 0, 1), (1, .5, 7, .6), (2, .5, 7, .6)), 82); s.nach('z', h, 63, (1, 2), .3, 70); s.schwellen('s', (0, .25), (s.beats, 1))         # Walzer wird Besessenheit
    [(s.n('o', b, d, x + 12, 70), s.n('g', b, d, x, 74), s.n('h', b, d, x - 12, 66 if b > 9 else 40)) for b, d, x in ((0, 1.9, 79), (2, .9, 77), (3, 1.9, 75), (5, .9, 74), (6, .9, 75), (7, .9, 77), (8, .9, 79), (9, 2.8, 84), (12, 1.9, 80), (14, .9, 79), (15, 1.9, 77), (17, .9, 74), (18, 2.8, 75), (21, 2.8, 79), (24, 1.9, 84), (26, .9, 82), (27, 2.8, 80), (30, 2.8, 79), (33, 2.8, 75), (36, 2.8, 79), (39, 2.8, 82))]; s.pause(100, 's3', -.15, (100, 'bis', 1))

    s = st('hebel', (101, 0), (104, 0), 76, lufs=-19, hall=.44, raum='kino', klang_aus=1.5)                       # Anwachsen bis zum Biest
    for n, p, l, o in (('k', 'kontrabass', 118, .1), ('t', 'tremolo', 98, -.2), ('p', 'posaune', 108, .3), ('tb', 'tuba', 112, 0), ('h', 'horn', 104, -.3), ('pk', 'pauke', 112, 0), ('g', 'taiko', 112, 0), ('u', 'chor', 96, 0), ('c', 'cello', 104, .2)): s.spur(n, p, l, o)
    a = s.beat(102); m = s.beat(103); e = s.beat(103, 's2'); s.n('k', 0, a, 26, 78); [s.n('pk', b, .5, 38, 62 + 36 * b / m, 0) for b in np.arange(s.beat(101, 'Hebel'), m, .5)]
    for k, b in enumerate(np.arange(a, m, 2)): x = 38 + k; s.n('t', b, 2.1, (x + 12, x + 18, x + 24), 66 + 4 * k); s.n('p', b, 1.8, (x, x + 6), 74 + 4 * k); s.n('c', b, 2, x + 12, 72); s.n('g', b, 1, 45, 84)
    s.schwellen('t', (0, .3), (m, 1), (s.beats, .8)); [s.akzent(q, 103, 0, .05, x, 1.6, 112) for q, x in (('p', (38, 44, 50)), ('tb', 26), ('h', (56, 62, 65)), ('pk', 38), ('g', 40))]; [s.akzent(q, 103, w, 0, x, 1.1, 104) for w, d in (('Flügel', 1), ('Maul', 3)) for q, x in (('p', (38 + d, 44 + d)), ('tb', 26 + d), ('h', (56 + d, 62 + d, 65 + d)), ('pk', 38 + d), ('g', 42))]; s.n('u', m, e - m, (50, 56, 62, 65), 88); s.n('c', e, 3, (57, 65), 70); s.akzent('u', 103, 's2', .1, (57, 62, 65), 2.4, 52)

    # =================================================== 9 · Elf Sekunden (104–118)
    s = st('ganz', (104, 0), (105, 0), 60, lufs=-20, hall=.4, raum='kino', hart=True, klang_aus=1.); s.spur('t', 'tremolo', 104); s.spur('p', 'pauke', 112); s.spur('h', 'horn', 104); s.n('t', 0, s.beats, (50, 57, 62, 64), 84); s.n('h', 0, s.beats, (57, 64), 70); [s.schwellen(q, (0, .2), (s.beats * .8, 1), (s.beats, 1)) for q in 'th']; [s.n('p', b, .1, 45, 40 + 60 * b / s.beats, 0) for b in np.arange(.5, s.beats, .125)]
    s = st('nacht_steht_auf', (105, 0), (106, 0), 66, lufs=-16, hall=.46, raum='weite', klang_aus=1.5)               # Heldenbild
    for n, p, l, o in (('u', 'chor', 108, 0), ('s', 'streicher', 106, -.1), ('h', 'horn', 114, -.25), ('p', 'posaune', 104, .25), ('t', 'tuba', 112, 0), ('tr', 'trompete', 96, .3), ('pk', 'pauke', 116, 0), ('g', 'schlag', 108, 0)): s.spur(n, p, l, o)
    b = s.beats; s.n('t', 0, b, 26, 104); s.n('p', 0, b, (50, 57, 62), 92); s.n('u', 0, b, (62, 65, 69, 74), 100); s.n('s', 0, b, (50, 57, 65, 69, 74, 77, 81), 96); s.n('pk', 0, 1, 38, 116); s.n('g', 0, 2, (36, 49), 112); [(s.ns('h', .25 + i * .3, .28 if i < 3 else 2., x, 112), s.ns('tr', .25 + i * .3, .28 if i < 3 else 2., x + 12, 88)) for i, x in enumerate((57, 62, 64, 65))]
    s = st('kampf', (106, 0), (109, 's1', -.3), 158, lufs=-17, hall=.3, raum='kino', hart=True, klang_aus=2)        # der große Kampf
    for n, p, l, o in (('s', 'streicher', 106, -.25), ('c', 'cello', 110, .25), ('k', 'kontrabass', 114, 0), ('h', 'horn', 114, -.3), ('p', 'posaune', 104, .3), ('tr', 'trompete', 96, .15), ('u', 'chor', 96, 0), ('pk', 'pauke', 112, 0), ('g', 'schlag', 106, 0), ('ta', 'taiko', 114, .1), ('ha', 'harfe', 90, .4)): s.spur(n, p, l, o)
    h = 'Dm Dm B C Dm Gm B A Dm F B C Gm Dm B A'.split(); s.brechung('s', h, 65, (0, 1, 2, 3, 2, 1, 2, 1), .5, .35, 82); s.brechung('c', h, 50, (0, 0, 1, 0, 2, 0, 1, 2), .5, .3, 86); s.bass('k', h, 3, ((0, .8, 0, 1), (1.5, .4, 0, .85), (2.5, .4, 0, .8), (3, .8, 0, .95)), 98); s.flaeche('u', h, 64, 70); s.bass('p', h, 4, ((0, .5, 0, 1), (1.5, .4, 7, .8), (3, .7, 0, .9)), 78)
    [s.n('g', k * 4 + b, .2, x, v) for k in range(s.takte) for b, x, v in ((0, 36, 104), (1.5, 36, 84), (2, 38, 74), (2.5, 36, 76), (3, 38, 62), (3.5, 38, 70))]; [s.n('ta', k * 4 + b, .5, x, v) for k in range(s.takte) for b, x, v in ((0, 43, 104), (.75, 48, 66), (1.5, 43, 88), (2.5, 48, 78), (3.25, 50, 70), (3.5, 43, 84))]; [s.n('g', k * 4, 2, 49, 86) for k in range(0, s.takte, 4)]; s.thema('h', 'D', MOLL, 4, 104, 0); s.thema('tr', 'D', MOLL, 5, 84, s.takt(107))
    for w in ('s1', 's2', 's3'): s.akzent('pk', 106, w, -.04, 38, .5, 112)
    s.pause(107, plan.SCHNIPP, -.02, (108, 0)); [s.akzent('ha', 108, 'oben', i * .07, x, 1, 88) for i, x in enumerate((98, 93, 89, 86, 81, 77, 74, 69, 65, 62, 57, 53, 50))]
    s = st('elf', (109, 's1', .1), (110, 0), 100, lufs=-27, hall=.24); s.spur('z', 'zupf', 104); [s.n('z', b, .2, x, 74) for b, x in ((0, 62), (.5, 61), (1, 60), (1.5, 59))]

    s = st('heller_ton', (110, 'auf mich', -.1), (114, 's1'), 60, lufs=-29, hall=.5, raum='weite', klang_aus=2)    # nur noch ein heller Ton
    s.klangflaeche((93,), 0, None, .05, 6000, .4, 2.5); s.klangflaeche((81, 88), s.beat(111), None, .012, 5000, 4, 3); s.spur('v', 'vibra', 70); s.akzent('v', 112, 's0', .6, 93, 3, 36); s.akzent('v', 113, 's2', 0, (91, 92), 3, 40)
    s = st('zeichen_im_weiss', (115, 0, -.05), (117, 0), 60, lufs=-25, hall=.6, raum='weite', klang_aus=3); s.spur('o', 'spieluhr', 112); s.zeichen('o', 115, 'Dreimal', 0, (81, 86, 88, 90), max(.24, min(.34, (u.am(115, 's3', .15) - u.am(115, 'Dreimal')) / 3.4)), 3, 80); s.akzent('o', 116, 0, .05, 88, .5, 56); s.akzent('o', 116, 'gut', .05, 86, 2.5, 52)
    s = st('ein_ort', (117, 0), (118, 0), 56, lufs=-29, hall=.6, raum='weite', klang_aus=1.5); s.spur('s', 'leise_streicher', 90); s.n('s', 0, s.beats * .9, (62, 69), 40); s.n('s', s.beat(117, 's1'), 3, (57, 64), 38)

    # =================================================== 10 · Die Nacht (119–126)
    s = st('sterne_gehen_auf', (119, 0, .2), (120, 0), 54, lufs=-23, hall=.6, raum='weite', klang_aus=3.5); s.spur('o', 'harfe', 100, .1); s.spur('c', 'celesta', 92, -.3); s.spur('u', 'uh', 84); s.klangflaeche((38, 50, 57, 64, 69), 0, None, .07, 2400, 1.5, 3); [s.n('o', i * .5, 3, x, 62) for i, x in enumerate((50, 57, 62, 66, 69, 74))]; s.n('u', 1, s.beats, (62, 66, 69), 48); [s.n('c', 1.2 + i * .35, 1.5, x, 52) for i, x in enumerate((86, 90, 93, 98))]
    s = st('lichter_aus', (120, 0), (121, 0, .05), 88, lufs=-19, hall=.46, raum='weite')                              # Straße für Straße
    h = 'Hm D G A'.split(); s.spur('s', 'streicher', 102, -.1); s.spur('h', 'harfe', 96, .3); s.spur('k', 'kontrabass', 106); s.spur('ho', 'horn', 100, -.25); s.spur('pk', 'pauke', 108); s.spur('g', 'schlag', 92); s.spur('u', 'chor', 84)
    s.flaeche('s', h, 64, 70); s.brechung('h', h, 69, (0, 1, 2, 3, 4, 5, 4, 3), .5, 1, 66); s.bass('k', h, 3, vel=80); [s.schwellen(q, (0, .35), (s.beats, 1)) for q in ('s', 'ho', 'u')]; s.flaeche('u', h, 66, 60, 1); s.thema('ho', 'D', DUR, 4, 84, 0, None, (0, 1)); [s.n('pk', b, .1, 45, 30 + 80 * (b - s.beats + 4) / 4, 0) for b in np.arange(s.beats - 4, s.beats, .125)]; s.n('g', s.beats - .02, 2, 49, 10)
    s = st('stern', (121, 0, .05), (123, 0), 106, lufs=-16.5, hall=.46, raum='weite', klang_aus=3.5)                     # das schönste Stück: Idas Zeichen im ganzen Orchester
    for n, p, l, o in (('v', 'streicher', 112, -.2), ('v2', 'streicher', 92, .2), ('h', 'horn', 106, -.25), ('p', 'posaune', 84, .3), ('tb', 'tuba', 92, 0), ('u', 'chor', 92, 0), ('ha', 'harfe', 96, .35), ('k', 'kontrabass', 108, 0), ('pk', 'pauke', 104, 0), ('g', 'schlag', 92, 0), ('c', 'glock', 72, .4), ('f', 'floete', 84, .2)): s.spur(n, p, l, o)
    h = H_DUR; s.bass('k', h, 3, ((0, 3.8, 0, 1),), 86); s.bass('tb', h, 3, vel=62); s.flaeche('v2', h, 62, 68); s.flaeche('u', h, 66, 66); s.flaeche('p', h, 55, 52); s.brechung('ha', h, 67, (0, 1, 2, 3, 4, 5, 4, 3), .5, 1, 66); e = s.takte
    s.thema('v', 'D', DUR, 5, 98, 0, e, schluss=4); s.thema('v', 'D', DUR, 4, 84, 0, e, schluss=4); s.thema('h', 'D', DUR, 4, 92, 0, e, schluss=4); q = 2 * round(s.takt(122) / 2); s.thema('f', 'D', DUR, 5, 72, q, e, [(q // 2 + i) % 4 for i in range(4)], schluss=4); s.thema('c', 'D', DUR, 6, 56, 0, e, schluss=4); s.n('g', 0, 3, 49, 96); s.n('pk', 0, 2, 38, 104); [s.n('pk', k * 4, 1, 38, 78) for k in range(2, e, 2)]
    s = st('hand_nehmen', (123, 0), (126, 0), 58, lufs=-25, hall=.46, raum='weite'); q = s.takt(124); h = s.ziel('Hm G D A'.split(), (q, 'Hm'), (q + 1, 'G'), (q + 2, 'Em'), (q + 3, 'A'), (q + 4, 'D'), (q + 5, 'D')); s.spur('k', 'klavier', 98, -.1); s.spur('c', 'cello', 104, .2); s.spur('s', 'leise_streicher', 84); s.spur('e', 'celesta', 80, .3); s.brechung('k', h, 64, (0, None, 1, None, 2, None, 1, None), .5, 1.2, 54); s.flaeche('s', h, 62, 50, q); s.thema('c', 'D', DUR, 3, 70, q, None, (2, 3)); s.zeichen('e', 125, 'diese Hand', -.1, (81, 86, 88, 90), .38, 2.6, 62); s.schwellen('s', (q * 4, .3), (s.beats, 1))
    s = st('das_war_die_nacht', (126, 0), (127, 0), 62, lufs=-21, hall=.5, raum='weite', klang_aus=3); h = s.ziel('G D/Fis Em A'.split(), ((126, 's1', 1.4), 'D'), (s.takte - 1, 'D')); s.spur('v', 'streicher', 104, -.1); s.spur('u', 'uh', 88); s.spur('ho', 'horn', 92, -.25); s.spur('k', 'kontrabass', 98); s.spur('ha', 'harfe', 92, .3); s.spur('ge', 'geige', 90, .15); s.flaeche('v', h, 64, 60); s.flaeche('u', h, 62, 52); s.bass('k', h, 3, vel=66); s.brechung('ha', h, 67, (0, 1, 2, 3, 4, 3, 2, 1), .5, 1, 54); [s.zeichen(a, 126, 's1', -.1, x, .42, 3.4, v) for a, x, v in (('ho', (57, 62, 64, 66), 78), ('ge', (81, 86, 88, 90), 64))]; s.schwellen('v', (0, .4), (s.beats * .6, 1), (s.beats, .6))

    # =================================================== 11 · Wer ist Nilo? (127–139)
    s = st('zu_schoen', (127, 0), (127, 's1', -.05), 72, lufs=-24, hall=.4, raum='weite'); s.spur('s', 'streicher', 92); s.spur('h', 'harfe', 96, .2); s.n('s', 0, s.beats, (50, 57, 62, 66, 69), 62); [s.n('h', i * .12, 2, x, 66) for i, x in enumerate((62, 66, 69, 74, 78, 81))]; s.spur('z', 'zupf', 100); s.akzent('s', 127, 's1', -.35, 65, .2, 40)
    s = st('zerfall', (127, 's2'), (130, 0), 60, lufs=-26, hall=.6, raum='weite', klang_aus=3)                       # Das Thema verliert seine Töne
    s.spur('o', 'spieluhr', 104, .1); s.spur('k', 'klavier', 80, -.3); s.spur('u', 'uh', 72); s.klangflaeche((38, 45, 52), 0, None, .05, 600, 3, 3); s.klangflaeche((62, 63), s.beat(129), None, .02, 1500, 3, 3); q = (81, 86, 88, 90); a0 = u.am(127, 's3') - s.a
    for a, m in ((a0, 4), (u.am(128, 0) - s.a, 3), (u.am(128, 's1') - s.a, 2), (u.am(128, 's2') - s.a, 1)): [s.ns('o', a + .1 + i * .45, .5 if i < 3 else 2, q[i], 66 - 3 * (4 - m)) for i in range(m)]
    s.n('k', s.beat(129), s.beat(129, 's1') - s.beat(129), (38, 50), 50); s.n('k', s.beat(129, 's1'), 4, (37, 49), 50); s.n('u', s.beat(129), s.beats, (50, 57), 40)
    s = st('verloren', (130, 0), (131, 0), 56, lufs=-27, hall=.6, raum='weite'); s.klangflaeche((38, 50, 57, 60), 0, None, .06, 900, .8, 1.5); s.spur('c', 'cello', 92); s.akzent('c', 130, 's1', .0, 57, 1, 54); s.akzent('c', 130, 's1', 1.1, 60, 1.6, 50)
    s = st('wolf_findet', (132, 0), (133, 0), 84, lufs=-24, hall=.34); s.spur('c', 'cello', 104, .15); s.spur('z', 'zupf', 92, -.2); s.spur('s', 'leise_streicher', 80); s.n('s', 0, s.beats, (50, 57, 62), 56); [s.n('c', b, d, x, 76) for b, d, x in ((0, .5, 57), (.5, .5, 62), (1, .5, 64), (1.5, 2.2, 66))]
    s = st('sessel', (133, .42), (134, 0), 60 * 7.75 / (u.am(133, 'bis') - u.am(133) - .42), lufs=-22, hall=.22, raum='kino', genau=True)                     # Konrad stößt im festen Takt an einen Sessel (szenen/k11a.py), die Musik stolpert genau mit
    s.spur('t', 'tuba', 108, .15); s.spur('f', 'fagott', 104, .25); s.spur('z', 'zupf', 104, -.15)
    for b in range(int((s.b - s.a) / s.sek + .6)): x = (43, 42, 43, 40, 38, 37, 38, 35)[b % 8]; s.n('t', b, .35, x, 92); s.n('z', b, .2, x + 12, 88); s.n('f', b + .5, .18, x + 19, 78); s.n('f', b + .75, .18, x + 18, 72)
    s = st('geheim_halten', (134, 0), (136, 0), 104, lufs=-25, hall=.22, raum='kino'); h = 'G G C D'.split(); s.spur('z', 'zupf', 100, -.15); s.spur('k', 'klarinette', 90, -.3); s.bass('z', h, 3, PIZZ, 82, 0, s.takt(135)); s.nach('z', h, 62, (1.5, 3.5), .2, 58, 0, s.takt(135)); [s.n('k', b, d, x, 64) for b, d, x in ((.5, .3, 74), (1, .3, 76), (1.5, .3, 74), (2, 1.2, 71))]
    s.pause(135, 0, -.05, (135, plan.GEHT_AUS, .1)); [s.akzent('k', 135, plan.GEHT_AUS, .2 + i * .2, x, .18, 62) for i, x in enumerate((71, 70, 69))]
    s = st('alte_haende', (136, 0), (138, 0), 60, lufs=-23, hall=.44, raum='weite'); q = s.takt(136, 's1'); h = s.ziel('D G'.split(), (q, 'D'), (q + 1, 'Hm'), (q + 2, 'G'), (q + 3, 'D'), (q + 4, 'G'), (q + 5, 'D')); s.spur('k', 'klavier', 96, -.1); s.spur('s', 'streicher', 92); s.spur('c', 'cello', 104, .2); s.spur('b', 'kontrabass', 92); s.spur('o', 'spieluhr', 88, .2); s.brechung('k', h, 64, (0, None, 1, None, 2, None, 1, None), .5, 1.2, 50, q); s.flaeche('s', h, 62, 54, q); s.bass('b', h, 3, vel=58, ab=q + 1); s.schwellen('s', (0, .2), (s.beat(137), 1), (s.beats, .8)); s.thema('c', 'D', DUR, 3, 74, q, None, (0, 1)); z = u.am(137, 's2') - s.a; y = (u.am(137, 'ende') - u.am(137, 's2')) / 10; [s.ns('o', z + i * y, .5, x, 62) for i, x in enumerate((74, 76, 78, 79, 81, 83, 85, 86, 88, 90))]
    s = st('gustav_wieder', (138, 's3'), (139, 0), 80, lufs=-26, hall=.3); s.spur('k', 'klarinette', 96, .1); s.spur('g', 'gitarre', 90, -.2); s.n('g', 0, 3, (55, 62, 67, 71), 62); [s.n('k', b, d, x, 64) for b, d, x in ((.5, .4, 74), (1, .25, 71), (1.25, .25, 74), (1.5, 1.6, 79))]
    s = st('sonne', (139, 0), (140, 0), 70, lufs=-16.5, hall=.5, raum='weite', klang_aus=4)                              # Sonnenaufgang
    for n, p, l, o in (('v', 'streicher', 110, -.1), ('h', 'horn', 112, -.25), ('p', 'posaune', 88, .25), ('k', 'kontrabass', 106, 0), ('u', 'chor', 88, 0), ('ha', 'harfe', 96, .3), ('pk', 'pauke', 106, 0), ('g', 'schlag', 88, 0), ('t', 'trompete', 76, .2)): s.spur(n, p, l, o)
    b = s.beats; m = max(1, min(b - 1, s.beat(139, 'Sonne'))); s.n('v', 0, m, (57, 62, 64, 69), 72); s.n('v', m, b - m + .5, (50, 57, 62, 66, 69, 74, 78, 81), 94); s.n('k', 0, m, 33, 78); s.n('k', m, b - m + .5, (26, 38), 92); s.n('u', m, b - m + .5, (62, 66, 69, 74), 84); s.n('p', m, b - m, (50, 57, 62), 74); s.n('pk', m, 2, 38, 104); s.n('g', m, 2, 49, 90); [s.n('pk', x, .1, 45, 30 + 60 * x / m, 0) for x in np.arange(0, m, .125)]; [s.n('ha', m + .08 * i, 3, x, 80) for i, x in enumerate((50, 57, 62, 66, 69, 74, 78, 81, 86))]; [(s.ns('h', s.t(m) + .25 + i * .34, .32 if i < 3 else 2.4, x, 104), s.ns('t', s.t(m) + .25 + i * .34, .32 if i < 3 else 2.4, x + 12, 72)) for i, x in enumerate((57, 62, 64, 66))]; s.schwellen('v', (0, .4), (m, 1), (b, .85))

    # =================================================== 12 · Licht aus (140–149)
    s = st('wieder_nacht', (140, 0), (143, 0), 84, lufs=-24, hall=.36); h = 'D A/Cis Hm G D Em G A'.split(); s.spur('g', 'gitarre', 98, -.2); s.spur('k', 'klarinette', 88, .25); s.spur('b', 'kbass', 92); s.spur('s', 'leise_streicher', 76); s.spur('e', 'celesta', 72, .35); s.brechung('g', h, 62, (0, 1, 2, 3, 2, 3, 1, 2), .5, 1, 60); s.bass('b', h, 3, vel=68); s.flaeche('s', h, 64, 46, 2); s.thema('k', 'D', DUR, 4, 66, 1, None, (0, 1, 2, 3)); s.akzent('e', 141, 's1', .0, (81, 85), .5, 60); s.akzent('e', 141, 's1', .25, (86, 90), 1.5, 62)
    s = st('fuesse', (143, 0), (144, 0, -.15), 104, lufs=-25, hall=.2, raum='zimmer'); h = 'G G C D'.split(); s.spur('f', 'fagott', 100, .2); s.spur('z', 'zupf', 100, -.2); s.bass('z', h, 3, PIZZ, 80); [s.n('f', k * 4 + b, d, x, 80) for k in range(0, s.takte - 1, 2) for b, d, x in ((0, .4, 43), (1, .4, 47), (2, .4, 50), (3, .2, 49), (3.5, .2, 48), (4, .4, 47), (5, .4, 45), (6, 1.2, 43))]; s.pause(143, 's0', -1, (143, 0)); s.pause(143, 's1', -.15, (143, 's1', .1)); s.pause(143, 'ende', -.1, (143, 'bis', 1))
    s = st('niemand_gefunden', (144, 0), (146, 0), 66, lufs=-25, hall=.46, raum='weite'); h = 'D G Hm G Em A D G'.split(); s.spur('k', 'klavier', 94, -.1); s.spur('c', 'cello', 104, .2); s.spur('s', 'leise_streicher', 78); s.brechung('k', h, 64, (0, 1, 2, 1, 3, 2, 1, 2), .5, 1, 50); s.flaeche('s', h, 62, 46); s.zeichen('c', 144, 's1', .1, (57, 62, 64, 62), .42, 2.6, 74)
    s = st('sie_brennt', (146, 0), (147, 0), 60, lufs=-25, hall=.5, raum='weite'); h = 'G D/Fis Em A'.split(); s.spur('s', 'leise_streicher', 86); s.spur('c', 'celesta', 88, .25); s.spur('v', 'vibra', 72, -.3); s.flaeche('s', h, 64, 48); q = s.beat(146, 'gebrannt', -.1); [s.n('c', q + i * .4, 1.5, x, 56) for i, x in enumerate((81, 83, 86, 90))]; s.n('v', s.beat(146, 's2'), 3, (74, 81), 48); s.schwellen('s', (0, .3), (s.beats, 1))
    s = st('einer', (147, 0, .15), (149, 0), 60, lufs=-26, hall=.55, raum='weite', klang_aus=3); s.spur('o', 'spieluhr', 104, .1); s.spur('s', 'leise_streicher', 78); q = u.am(147, 'ende', -.15) - s.a; s.n('s', 0, s.beats, (50, 57, 62), 40); [s.ns('o', q + i * .34, .5, x, 62) for i, x in enumerate((81, 86))]; q = u.am(148, 'Zöpfe') - s.a; [s.ns('o', q + .1 + i * .34, 1.2, x, 64) for i, x in enumerate((81, 86, 88))]
    s = st('winken', (149, 0, .1), (149, 'bis'), 60, lufs=-23, hall=.6, raum='weite', klang_aus=5.5); s.spur('o', 'spieluhr', 116, .05); s.spur('c', 'celesta', 84, -.15); s.spur('s', 'leise_streicher', 78)                            # letzter Ton bleibt offen (Quinte)
    w = (u.am(149, 'bis') - u.am(149)) / 10; s.zeichen('o', 149, 2 * w, 0, (81, 86, 88, 93), w, 4.5, 92); s.zeichen('c', 149, 2 * w, 0, (69, 74, 76, 81), w, 4.5, 58); s.n('s', 0, s.beats, (50, 57, 64), 40)
    return L
