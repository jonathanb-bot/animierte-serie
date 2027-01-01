"""Die Partitur von „NULL“, Folge 1, Stück für Stück. Werkzeuge und Instrumente in musik.py, Anker in klang.py (Uhr.am), Zeitpunkte aus den Szenen in plan.py.
Grundton des Films ist D. Kael: Groove aus Bass und Schnipsen. Das Leitmotiv „Null“ fällt D–A–F und der letzte Ton fehlt. Malzar: Orgel, D–Es. Leon: Trompeten in B, immer etwas zu laut.
Wenn Kael ablehnt, hört alles auf: diese Spannen stehen in plan.STILLE, die Stücke enden dort hart."""
from musik import *
import plan
VOLL = ((0, 1.8, 0, 1.), (2, 1.8, 0, .9))


def stuecke(u):
    L = []
    def st(name, von, bis, bpm, takt=4, **k): s = Stueck(u, name, u.am(*von), u.am(*bis), bpm, takt, **k); L.append(s); return s
    def viele(s, *z):
        for n, p, l, o in z: s.spur(n, p, l, o)
    def trommeln(s, sp, h=38, ab=0, bis=None, vel=96, muster=(0, 1.5, 2, 3, 3.5)):
        for k in range(ab, s.takte if bis is None else bis):
            for b in muster:
                if b < s.vt: s.n(sp, k * s.vt + b, .5, h, vel * (1 if b == 0 else .78))
    def treiben(s, sp, h, mitte, ab=0, bis=None, vel=80, schritt=.5):
        """Streicher in Achteln oder Sechzehnteln, immer wieder derselbe Griff in den Akkord."""
        v = None
        for k in range(ab, s.takte if bis is None else bis):
            v = lage(akkord(h[k % len(h)])[1], mitte, v)
            for j in range(int(s.vt / schritt)): s.n(sp, k * s.vt + j * schritt, schritt * .6, (v[0], v[2 % len(v)], v[1], v[2 % len(v)])[j % 4], vel * (1.15 if j % 4 == 0 else .85), .004)

    # =================================================== 1 · Eine zerstörte Welt
    s = st('untergang', (101, 0), (104, .05), 76, lufs=-19.5, hall=.44, raum='weite', hart=True)
    h = s.ziel('Dm Dm B Gm Es Es Asus A'.split(), ((102, 0, 0), 'Dm'), ((103, 0, 0), 'B'))
    viele(s, ('c', 'chor', 108, 0), ('s', 'streicher', 104, -.2), ('o', 'cello', 104, .25), ('k', 'kontrabass', 112, .1), ('h', 'horn', 108, -.3), ('p', 'posaune', 100, .35), ('t', 'taiko', 118, 0), ('g', 'schlag', 92, 0), ('pk', 'pauke', 110, .1))
    s.flaeche('c', h, 65, 84); s.flaeche('s', h, 60, 76); s.bass('k', h, 2, VOLL, 92); s.bass('p', h, 3, ((0, 3.6, 0, 1), (0, 3.6, 7, .8)), 78); treiben(s, 'o', h, 50, vel=82); trommeln(s, 't', 40, vel=104); s.n('g', 0, 4, 49, 100); s.n('pk', 0, 2, 38, 112)
    s.null('h', .5, okt=4, schritt=1.5, vel=104); q = max(1, s.takt(102)) * 4; s.null('h', q + .5, okt=4, schritt=1.5, vel=80); s.schwellen('c', (0, .95), (max(1, q - 1), .8), (q, .55), (s.beats, 1))

    s = st('es_dreht_sich', (106, 0), (107, 0), 60, lufs=-27, hall=.4, raum='weite'); viele(s, ('t', 'tremolo', 92, -.1), ('k', 'kontrabass', 110, .2)); n = s.beats
    s.n('k', 0, n, 27, 84); s.n('t', 0, n, (50, 51, 57), 72); s.schwellen('t', (0, .15), (n, 1)); s.schwellen('k', (0, .3), (n, 1))

    s = st('strahl', (107, 0), (109, plan.ABGELEHNT), 152, lufs=-18.5, hall=.34, raum='weite', hart=True)
    h = 'Dm Dm Es Es Fm Fm Ges A'.split(); viele(s, ('c', 'chor', 112, 0), ('h', 'blech', 108, -.2), ('p', 'posaune', 108, .3), ('o', 'streicher', 104, -.3), ('k', 'kontrabass', 116, .1), ('t', 'taiko', 120, 0), ('g', 'schlag', 96, .1), ('tr', 'tremolo', 92, .3))
    s.flaeche('c', h, 67, 92); treiben(s, 'o', h, 58, vel=92, schritt=.25); s.bass('k', h, 2, VOLL, 100); trommeln(s, 't', 40, vel=112, muster=(0, .75, 1.5, 2, 2.75, 3.5))
    for k in range(s.takte): s.n('p', k * 4, 1.3, akkord(h[k % 8])[0] + 48 - 12 * (akkord(h[k % 8])[0] > 7), 100); s.n('h', k * 4 + 1.5, 2, lage(akkord(h[k % 8])[1], 60), 92)
    s.n('g', s.beat(108, 0), 4, 49, 110); s.n('tr', 0, s.beats, (74, 75, 81), 80); s.schwellen('tr', (0, .2), (s.beats, 1)); s.schwellen('c', (0, .6), (s.beats, 1))

    s = st('nur_rang_f', (110, plan.NACH_110), (113, 0), 70, lufs=-28, hall=.3, raum='zimmer'); viele(s, ('z', 'zupf', 104, .1), ('c', 'celesta', 92, -.2))
    s.null_am('z', 110, 'bis', -.15, (62, 57, 53), .42, 78, .6)                       # der vierte Ton kommt nicht

    s = st('drei_tage_zuvor', (113, 0), (201, 0), 72, lufs=-22, hall=.5, raum='weite', klang_aus=3); viele(s, ('p', 'pauke', 112, 0), ('s', 'streicher', 96, -.1), ('k', 'kontrabass', 110, .1), ('h', 'horn', 100, -.2), ('c', 'celesta', 84, .3))
    a = plan.TITEL_113; s.akzent('p', 113, a, 0, (26, 38), 2, 116); s.akzent('s', 113, a, 0, (50, 57, 62), 2.2, 76); s.akzent('k', 113, a, 0, (26, 38), 2.2, 96); s.null_am('h', 113, a, .1, (62, 57, 53), .45, 88, 1.); s.null_am('c', 113, a, .1, (86, 81, 77), .45, 62, 1.5)

    # =================================================== 2 · Die Erweckung
    s = st('weltregel', (201, 0), (205, 0), 92, lufs=-24, hall=.44, raum='halle')
    h = s.ziel('Dm Dm B C Dm F Gm A'.split(), ((203, 's1', 0), 'B'), ((204, 0, 0), 'Gm'), (s.takte - 1, 'A')); viele(s, ('h', 'harfe', 100, -.3), ('s', 'leise_streicher', 92, 0), ('c', 'celesta', 84, .3), ('k', 'kontrabass', 96, .1), ('u', 'chor', 90, 0), ('v', 'cello', 92, .2), ('z', 'zupf', 88, -.1))
    s.brechung('h', h, 66, (0, 1, 2, 3, 4, 3, 2, 1), .5, 1.2, 60); s.flaeche('s', h, 58, 54); s.bass('k', h, 3, vel=62); q = s.takt(203, 's1'); s.flaeche('u', h, 62, 64, q); s.schwellen('u', (q * 4, .2), (s.beats, 1)); s.bass('z', h, 3, ((0, .3, 0, 1), (1.5, .3, 7, .8), (3, .3, 12, .7)), 74)
    for k in range(0, s.takte - 2, 4): s.null('c', k * 4 + 1, okt=5, vel=62, lang=1.6)
    s.null('v', s.takt(203) * 4, okt=3, schritt=1.5, vel=76); s.n('v', s.takt(204) * 4, 6, (43, 50), 72)

    s = st('einzug', (205, 0), (208, plan.SAEULE), 104, lufs=-21, hall=.36, raum='halle')                       # feierlich, eine Spur zu feierlich
    h = s.ziel('B F/A Gm Es B/D Es F F'.split(), (s.takte - 1, 'F')); viele(s, ('t', 'trompete', 96, .25), ('h', 'horn', 104, -.25), ('s', 'streicher', 98, 0), ('k', 'kontrabass', 106, .1), ('tb', 'tuba', 92, .2), ('p', 'pauke', 104, 0), ('g', 'schlag', 84, -.1), ('c', 'chor', 84, 0))
    s.flaeche('s', h, 63, 70); s.flaeche('h', h, 55, 66); s.bass('k', h, 3, ((0, .9, 0, 1), (2, .9, 7, .85)), 84); s.bass('tb', h, 3, ((0, .9, 0, 1),), 70)
    def fanfare(k, v=92):
        for b, d, x in ((0, .7, 65), (.75, .2, 65), (1, .9, 70), (2, .9, 74), (3, .45, 72), (3.5, .45, 74), (4, 2.6, 77), (7, .4, 74), (7.5, .4, 75), (8, .9, 77), (9, .9, 75), (10, .9, 74), (11, .9, 72), (12, 3, 70)):
            if k * 4 + b < s.beats: s.n('t', k * 4 + b, d, x, v); s.n('t', k * 4 + b, d, x - 5 if x - 5 in (65, 70, 72, 60, 67, 69) else x - 8 if (x - 8) % 12 in (10, 0, 2, 3, 5, 7, 9) else x - 7, v * .72)
    fanfare(0); fanfare(max(1, s.takt(207)), 98)
    for k in range(s.takte): s.n('p', k * 4, .8, 34 + 12 if k % 2 == 0 else 41, 84); [s.n('g', k * 4 + b, .1, 38, 50) for b in (1, 1.75, 2, 3, 3.5)]
    s.flaeche('c', h, 65, 60, s.takt(207)); s.schwellen('c', (s.takt(207) * 4, .2), (s.beats, 1))

    s = st('saeule', (208, plan.SAEULE), (210, 0), 84, lufs=-19, hall=.46, raum='weite', klang_aus=3)            # das goldene Licht
    h = s.ziel('B Es F B'.split(), (0, 'Badd9'), ((209, 0, 0), 'Es'), (s.takte - 1, 'F')); viele(s, ('c', 'chor', 112, 0), ('s', 'streicher', 108, -.1), ('b', 'blech', 96, .2), ('h', 'harfe', 104, -.3), ('g', 'glock', 84, .3), ('k', 'kontrabass', 112, .1), ('p', 'pauke', 112, 0), ('sg', 'schlag', 92, 0))
    s.flaeche('c', h, 68, 88); s.flaeche('s', h, 67, 84); s.flaeche('b', h, 58, 76); s.bass('k', h, 2, vel=92); s.brechung('h', h, 72, (0, 1, 2, 3, 4, 5, 6, 7), .25, 1, 66); s.n('p', 0, 3, 34, 118); s.n('sg', 0, 4, 49, 112); [s.n('g', i * .5, 1, x, 62) for i, x in enumerate((82, 86, 89, 94, 98))]

    s = st('leon', (210, 0), (211, 'ende', .05), 112, lufs=-23, hall=.3, raum='halle', hart=True); h = s.ziel('B Gm Es F'.split(), (s.takte - 1, 'F')); viele(s, ('t', 'trompete', 96, .2), ('s', 'streicher', 94, -.1), ('k', 'kontrabass', 100, .1), ('h', 'horn', 92, -.3), ('g', 'schlag', 72, 0))
    s.flaeche('h', h, 57, 64); s.nach('s', h, 65, (0, .75, 1.5, 2, 2.75, 3.5), .3, 74); s.bass('k', h, 3, ((0, .5, 0, 1), (1.5, .4, 0, .8), (2, .5, 7, .9)), 86); q = s.beat(211); [s.n('t', q + b, d, x, 90) for b, d, x in ((0, .5, 70), (.5, .25, 74), (.75, .25, 77), (1, 1.3, 82))]

    s = st('ticken', (212, 'ende', .3), (215, 0), 60, lufs=-34, hall=.3, raum='halle', hart=True); s.spur('g', 'schlag', 100); d = (s.b - s.a); [s.ns('g', x, .1, 76 + i % 2, 84) for i, x in enumerate(np.arange(.1, d, .5)) if not u.am(213) - .1 < s.a + x < u.am(213, 'ende', .1)]

    s = st('schlurfen', (216, .2), (218, plan.HAND_218), 88, lufs=-25, hall=.24, raum='halle', hart=True)        # Kael schlurft: Fagott, Zupfbass, keinerlei Eile
    h = 'Dm Gm Dm A'.split(); viele(s, ('f', 'fagott', 104, .2), ('z', 'zupf', 104, -.15), ('k', 'kontrabass', 96, .1), ('kl', 'klarinette', 80, -.3)); s.bass('z', h, 3, ((0, .3, 0, 1), (2, .3, 7, .85)), 90); s.nach('kl', h, 60, (1, 3), .2, 54)
    for k in range(0, s.takte, 2): [s.n('f', k * 4 + b, d, x, 82, .02) for b, d, x in ((.1, .7, 50), (1, .4, 53), (1.6, .3, 55), (2, .5, 56), (2.6, 1.1, 57), (4.1, .7, 55), (5, .4, 53), (5.6, .3, 52), (6, 1.3, 50))]

    s = st('fuenf_sekunden', (218, plan.HAND_218, .5), (219, plan.SCHWARZ_219), 60, lufs=-33, hall=.34, raum='halle', hart=True); s.spur('g', 'schlag', 104); [s.ns('g', x, .1, 76 + i % 2, 78 + 3 * min(i, 8)) for i, x in enumerate(np.arange(.1, s.b - s.a, .5))]

    s = st('fehler', (219, plan.FEHLER_219), (220, 'ende', .05), 72, lufs=-22, hall=.5, raum='weite', hart=True); n = s.beats; viele(s, ('k', 'kontrabass', 116, 0), ('t', 'tremolo', 96, -.3), ('u', 'chor', 96, .1), ('c', 'celesta', 96, .3), ('p', 'pauke', 104, 0)); s.spur('c2', 'celesta', 84, -.3, -38)
    q = s.beat(220); s.n('p', 0, 2, 38, 104); s.n('k', 0, q, (26, 38), 96); s.n('t', 0, q, (62, 63, 69), 74); s.schwellen('t', (0, .2), (q, 1), (q + .2, .2), (n, .2)); s.n('u', .5, q - .5, (50, 51, 57), 72); s.null('c', .5, okt=5, schritt=.75, vel=84, lang=1.5); s.null('c2', 3, okt=5, schritt=.75, vel=70, lang=1.5); s.klangflaeche((38, 45, 51), 0, None, .05, 700, .5, .3)

    s = st('gelaechter', (221, .1), (222, 'ende', .05), 144, lufs=-25, hall=.24, raum='halle', hart=True); h = 'B F7 F7 B'.split(); viele(s, ('t', 'tuba', 106, .2), ('p', 'posaune', 84, -.2), ('x', 'xylo', 84, .35), ('k', 'klarinette', 92, -.3)); s.bass('t', h, 3, ((0, .4, 0, 1), (2, .4, 7, .9)), 90); s.nach('p', h, 58, (1, 3), .2, 62)
    for k in range(0, s.takte, 2): [(s.n('k', k * 4 + b, d, x, 78), s.n('x', k * 4 + b, .2, x + 12, 56)) for b, d, x in ((0, .3, 77), (.5, .3, 76), (1, .3, 75), (1.5, .3, 74), (2, .7, 70), (3, .7, 74), (4, .3, 72), (4.5, .3, 71), (5, .3, 72), (5.5, .3, 75), (6, 1.2, 69))]

    s = st('hausaufgaben', (223, 'ende', .12), (301, 0), 100, lufs=-27, hall=.2, raum='zimmer'); viele(s, ('z', 'ebass', 108, 0), ('v', 'vibra', 88, .2)); s.null_am('z', 223, 'ende', .14, (50, 45, 41), .2, 88, .7); s.schnips_am(223, 'ende', .74, .9)

    # =================================================== 3 · Der Schwächste der Schule
    def frech(s, h, ab=0, bis=None, melodie=True, laut=1.):
        viele(s, ('b', 'ebass', 112, 0), ('e', 'epiano', 88, -.25), ('g', 'gedaempft', 84, .3), ('d', 'besen', 84, .1), ('v', 'vibra', 84, .2)); bis = s.takte if bis is None else bis; s.groove('b', h, ab, bis, 90 * laut); v = None
        for k in range(ab, bis):
            v = lage(akkord(h[k % len(h)])[1], 62, v); [s.n('e', k * 4 + b, .22, v, 66 * laut) for b in ((1.5, 3.5) if k % 2 else (.5, 3.5))]
            for b in np.arange(0, 4, .5): s.n('d', k * 4 + b + (.08 if b % 1 else 0), .1, 42, (52 if b % 1 == 0 else 38) * laut)
            [s.n('g', k * 4 + b, .12, v[i], 52 * laut) for b, i in ((.75, 0), (1.25, 2), (2.75, 1), (3.25, 2))]
        if melodie:
            for k in range(ab + 2, bis - 1, 4): s.null('v', k * 4, okt=5, schritt=.75, vel=74 * laut, lang=.7); [s.n('v', k * 4 + b, d, x, 66 * laut) for b, d, x in ((4, .3, 72), (4.5, .3, 74), (5.25, .6, 69))]
    G4 = 'Dm7 G7 Dm7 B'.split()
    s = st('schulhof', (301, 0), (306, .0), 104, lufs=-22.5, hall=.16, raum='zimmer', hart=True, genau=True); frech(s, s.ziel(G4, (s.takte - 1, 'A7')))

    s = st('drohung', (307, 0), (308, plan.WEG_308), 120, lufs=-24, hall=.3, raum='halle', hart=True); n = s.beats; viele(s, ('t', 'tremolo', 96, -.2), ('b', 'blech', 92, .2), ('k', 'kontrabass', 110, 0)); s.n('t', 0, n, (58, 62, 65), 74); s.n('k', 0, n, (34, 46), 88); s.schwellen('t', (0, .2), (n, 1)); q = s.beat(308); s.n('b', q, n - q, (53, 58, 62, 68), 84)

    s = st('noch_einer', (310, 0), (310, plan.WEG_310), 120, lufs=-22, hall=.3, raum='halle', hart=True); n = s.beats; viele(s, ('t', 'tremolo', 96, -.2), ('b', 'blech', 100, .2), ('k', 'kontrabass', 110, 0)); s.n('t', 0, n, (59, 63, 66), 84); s.n('k', 0, n, (35, 47), 92); s.n('b', .1, n, (54, 59, 63, 69), 94)

    s = st('mensa', (310, plan.WEG_310, .7), (312, 0), 104, lufs=-26, hall=.14, raum='zimmer', hart=True, genau=True); s.spur('b', 'ebass', 112, 0); s.groove('b', G4, vel=82)

    s = st('kragen', (312, 0), (313, plan.EIS_313), 132, lufs=-24, hall=.3, raum='halle', hart=True); n = s.beats; viele(s, ('o', 'streicher', 100, -.2), ('k', 'kontrabass', 108, .1), ('b', 'posaune', 88, .2)); treiben(s, 'o', 'Bm Bm Ges F'.split() if 0 else 'Gm Gm Es F'.split(), 55, vel=82, schritt=.25); s.bass('k', 'Gm Gm Es F'.split(), 3, VOLL, 88); s.n('b', 0, 1.5, (43, 50), 84)

    s = st('mira', (313, plan.EIS_313), (317, 'bis', -.3), 108, lufs=-24, hall=.42, raum='halle')               # kühl, klar, gläsern, in h-Moll
    h = s.ziel('Hm Hm G Em Hm Fis Hm G'.split(), (s.takte - 1, 'Hm')); viele(s, ('c', 'celesta', 92, .3), ('g', 'glock', 72, -.3), ('o', 'geige', 88, -.2), ('b', 'bratsche', 84, .2), ('k', 'kontrabass', 96, 0), ('v', 'vibra', 84, .1)); treiben(s, 'o', h, 69, vel=62); s.brechung('c', h, 76, (3, 2, 1, 0, 1, 2, 3, 4), .5, .8, 58); s.bass('k', h, 3, vel=66); s.flaeche('b', h, 62, 52)
    [s.n('g', i * .25, .8, x, 60) for i, x in enumerate((95, 90, 86, 83, 78))]; [s.n('v', k * 4 + b, d, x, 72) for k in range(2, s.takte - 1, 4) for b, d, x in ((0, 1.4, 78), (1.5, .4, 76), (2, 1.9, 73), (4, 1.4, 74), (5.5, .4, 73), (6, 1.9, 71))]; s.pause(316, 's0', -.12, (316, 'ende', .15))

    s = st('kuemmern', (318, 0), (318, 'ende', .05), 84, lufs=-26, hall=.3, hart=True); h = s.ziel('G D/Fis Em A'.split(), (s.takte - 1, 'A')); viele(s, ('g', 'gitarre', 98, -.2), ('s', 'leise_streicher', 84, .1), ('v', 'cello', 80, .2)); s.brechung('g', h, 62, (0, 1, 2, 3, 2, 1, 2, 1), .5, 1, 60); s.flaeche('s', h, 64, 48); s.bass('v', h, 3, vel=54)

    s = st('schon_essen', (319, 'ende', .15), (401, 0), 104, lufs=-23, hall=.14, raum='zimmer', klang_aus=1., genau=True); frech(s, ['Dm7', 'Dm7'], melodie=False); s.null('v', max(0, s.beats - 3), okt=4, schritt=.5, vel=78, lang=.6)

    # =================================================== 4 · Das Geheimnis
    s = st('nacht', (401, .3), (405, 0), 72, lufs=-26.5, hall=.42, raum='saal'); h = s.ziel('Dm9 B Fmaj7 C'.replace('Dm9', 'Dmadd9').split(), (s.takte - 1, 'Asus')); viele(s, ('k', 'klavier', 92, -.1), ('e', 'epiano', 80, .2), ('s', 'leise_streicher', 78, 0), ('v', 'cello', 84, .25))
    s.brechung('k', h, 64, (0, None, 2, None, 1, None, 2, None), .5, 1.4, 54); s.flaeche('e', h, 60, 44); s.flaeche('s', h, 57, 42); [s.null('k', k * 4, okt=5, vel=64, lang=1.3) for k in range(1, s.takte, 3)]; s.pause(404, 0, -.1, (404, 'ende', .05))

    s = st('abgrund', (406, plan.BRUCH_406), (410, plan.FALL_410), 60, lufs=-23, hall=.56, raum='weite', hart=True)
    viele(s, ('u', 'chor', 100, 0), ('uh', 'uh', 92, .2), ('k', 'kontrabass', 116, 0), ('h', 'horn', 104, -.3), ('t', 'tremolo', 88, .3), ('c', 'celesta', 92, .3), ('p', 'pauke', 108, 0), ('o', 'orgel', 84, 0)); n = s.beats; q7, q8, q9 = (s.beat(x) for x in (407, 408, 409))
    s.n('p', 0, 3, (26, 38), 116); s.n('k', 0, n, (26, 38), 92); s.klangflaeche((26, 38, 45, 51, 57), 0, None, .07, 620, 2.5, .3); s.n('uh', 1, q7 - 1, (50, 51, 57), 60); s.null('h', q7 + .3, okt=3, schritt=1.5, vel=96); s.n('u', q7, q8 - q7, (50, 57, 62, 65), 74); s.n('o', q7 + 3.5, max(1, q8 - q7 - 3.5), (38, 50, 51), 62)
    s.schwellen('u', (q7, .25), (q8, 1)); s.n('t', q8, max(1, q9 - q8), (62, 63, 68, 69), 78); s.n('u', q8, max(1, q9 - q8), (51, 56, 62, 68), 84); s.n('p', q8, 2, 32, 108); [s.null('c', q7 + 2 + i * 3, okt=6, schritt=.5, vel=58 - 8 * i, lang=2) for i in range(2)]

    s = st('wiegenlied', (410, plan.FALL_410, .5), (412, 0), 66, 3, lufs=-29, hall=.4); h = 'D G D A'.split(); viele(s, ('o', 'spieluhr', 92, .1), ('s', 'leise_streicher', 70, 0)); s.flaeche('s', h, 62, 40); s.brechung('o', h, 74, (0, 2, 3, 2, 1, 2), .5, .9, 56)

    s = st('auge', (412, 0), (413, 'bis', -.05), 54, lufs=-23, hall=.56, raum='weite', hart=True); n = s.beats; viele(s, ('k', 'kontrabass', 120, 0), ('t', 'tremolo', 92, -.3), ('u', 'chor', 100, 0), ('p', 'pauke', 104, 0), ('ps', 'posaune', 108, .2)); q = s.beat(412, plan.AUGE_412); r = s.beat(413)
    s.n('k', 0, n, (26, 27), 92); s.klangflaeche((26, 38, 39, 50), 0, None, .07, 480, 2., .1); s.n('t', 0, n, (57, 58, 63), 64); s.schwellen('t', (0, .1), (q, .8), (r, .35), (n, 1)); s.n('p', q, 3, 26, 122); s.n('ps', q, r - q, (38, 44), 102); s.n('u', q, n - q, (50, 51, 56), 80); q = s.beat(413, 'ende'); s.n('ps', q, n - q + 1, (38, 39, 45), 108); s.n('p', q, 2, 26, 110)

    # =================================================== 5 · Die Dungeon-Prüfung
    s = st('aufbruch', (501, 0), (504, 'ende', .05), 126, lufs=-22.5, hall=.3, raum='halle', hart=True); h = s.ziel('G D/Fis Em C G C D D'.split(), (s.takte - 1, 'D')); viele(s, ('h', 'horn', 104, -.25), ('o', 'streicher', 92, .15), ('k', 'kontrabass', 104, .1), ('f', 'floete', 76, .3), ('g', 'schlag', 76, 0), ('z', 'zupf', 88, -.2), ('hf', 'harfe', 84, .3))
    treiben(s, 'o', h, 62, vel=66); s.bass('k', h, 3, ((0, .9, 0, 1), (1.5, .4, 0, .8), (2, .9, 7, .9)), 84); s.nach('z', h, 66, (1, 3), .2, 60); [s.n('g', k * 4 + b, .1, 38, 44) for k in range(s.takte) for b in (1, 1.75, 2.5, 3, 3.5)]
    for k in range(0, s.takte - 1, 4): [s.n('h', k * 4 + b, d, x, 88 if k == 0 else 66) for b, d, x in ((0, 1.4, 67), (1.5, .4, 62), (2, 1.9, 71), (4, .9, 69), (5, .9, 67), (6, 1.9, 66), (8, 1.4, 67), (9.5, .4, 69), (10, 1.9, 71), (12, 3, 72)) if k * 4 + b < s.beats]
    s.brechung('hf', h, 72, (0, 1, 2, 3, 4, 3, 2, 1), .5, .8, 46)

    s = st('gruppe_sieben', (505, 0), (508, 'ende', .05), 100, lufs=-26, hall=.2, raum='zimmer', hart=True); h = s.ziel('Gm Gm Cm D7'.split(), (s.takte - 1, 'D7')) if 'Cm' else 0; viele(s, ('z', 'zupf', 104, -.1), ('k', 'klarinette', 84, .25), ('f', 'fagott', 88, -.25)); s.bass('z', h, 3, ((0, .3, 0, 1), (2, .3, 7, .9)), 84); s.nach('k', h, 62, (1, 3), .2, 54); q = s.beat(507); [s.n('f', q + b, .25, x, 74) for b, x in ((0, 55), (.25, 55), (.75, 58), (1.5, 57), (2, 54))]

    s = st('nicht_kaempfen', (511, 'ende', .06), (512, 0, .2), 104, lufs=-26, hall=.14, raum='zimmer', hart=True); s.spur('b', 'ebass', 112, 0); s.null_am('b', 511, 'ende', .08, (50, 45, 41), .14, 88, .7)

    s = st('portal', (512, 0), (514, 0), 84, lufs=-23, hall=.56, raum='weite'); h = s.ziel('D#4 D E/D D'.replace('E/D', 'A/D').split(), (s.takte - 1, 'Hm')); viele(s, ('h', 'harfe', 104, -.3), ('s', 'streicher', 92, 0), ('u', 'uh', 84, .1), ('g', 'glock', 72, .3), ('k', 'kontrabass', 96, 0), ('c', 'celesta', 84, .2)); s.brechung('h', h, 69, (0, 1, 2, 3, 4, 5, 6, 7), .25, 1.4, 58); s.flaeche('s', h, 67, 64); s.flaeche('u', h, 62, 58); s.bass('k', h, 2, vel=72); s.schwellen('s', (0, .3), (s.beats * .5, 1), (s.beats, .5)); [s.n('g', s.beat(513) + i * .5, 1, x, 58) for i, x in enumerate((93, 90, 88, 86))]

    s = st('hoehle', (514, 0), (516, 0), 144, lufs=-21.5, hall=.28, raum='halle', hart=True); h = s.ziel('Hm Hm G A Hm D G A'.split(), (s.takte - 1, 'A')); viele(s, ('o', 'streicher', 98, -.2), ('k', 'kontrabass', 108, .1), ('b', 'blech', 92, .25), ('g', 'schlag', 88, 0), ('t', 'trompete', 84, -.3))
    treiben(s, 'o', h, 60, vel=80, schritt=.25); s.bass('k', h, 3, ((0, .9, 0, 1), (1.5, .4, 0, .8), (2.5, .9, 7, .9)), 92); [s.n('g', k * 4 + c, .1, x, v) for k in range(s.takte) for c, x, v in ((0, 36, 88), (1, 38, 66), (1.5, 36, 60), (2.5, 36, 76), (3, 38, 72), (3.5, 38, 50))]
    for k in range(0, s.takte, 2): [s.n('b', k * 4 + b, d, (x, x - 5), 84) for b, d, x in ((0, 1.3, 66), (1.5, .4, 66), (2, 1.8, 69), (4, 1.3, 71), (5.5, .4, 69), (6, 1.8, 66))]
    A = plan.A514; s.pause(514, A[3], 0, (514, A[4])); s.pause(514, A[6], 0, (515, 0))                         # zweimal Schnitt auf Kael mit dem Handy: das Orchester ist weg, nur sein Groove läuft
    for i, (v, w) in enumerate((((514, A[3]), (514, A[4])), ((514, A[6]), (515, 0)))): s = st('handy%d' % (i + 1), v, w, 104, lufs=-25, hall=.14, raum='zimmer', hart=True, genau=True, klang_aus=.6); s.spur('b', 'ebass', 112, 0); s.groove('b', ['Dm7'], vel=86)

    s = st('rot', (516, plan.BEBEN_516), (522, 0), 96, lufs=-20.5, hall=.48, raum='weite', hart=True); n = s.beats; viele(s, ('k', 'kontrabass', 118, 0), ('t', 'tremolo', 96, -.3), ('b', 'blech', 108, .1), ('u', 'chor', 104, 0), ('p', 'pauke', 112, 0), ('tk', 'taiko', 110, 0), ('o', 'cello', 100, .25), ('ho', 'horn', 104, -.2)); q7, q8, q9, q0, q1 = (s.beat(x) for x in (517, 518, 519, 520, 521))
    s.n('p', 0, 3, 38, 116); s.n('k', 0, q8, (26, 38), 92); [s.n('o', b, .35, 38 if b % 2 == 0 else 39, 84) for b in np.arange(0, n, .5)]; [s.n('tk', b, .5, 40, 92 if b % 4 == 0 else 70) for b in np.arange(0, n, 2)]; s.n('t', 0, q8, (62, 68), 70); s.null('ho', .5, okt=4, schritt=1, vel=92)
    for i, x in enumerate(plan.RAENGE_518):                                                                       # E, C, A, S, SS: jeder Rang ein Halbton höher und ein Ton dicker
        a = s.beat(518, ('teil', x)); e = s.beat(518, ('teil', plan.RAENGE_518[i + 1])) if i < 4 else q9 + 1; v = [50 + i, 57 + i, 62 + i, 65 + i, 68 + i, 74 + i][:2 + i]; s.n('b', a, e - a, v, 78 + 9 * i); s.n('k', a, e - a, 26 + i, 94); s.n('p', a, 1, 38 + i, 88 + 8 * i)
        if i > 2: s.n('u', a, e - a, v, 84 + 6 * i)
    s.n('u', q9 + 1, q0 - q9 - 1, (50, 51, 57), 76); s.n('k', q9, n - q9, (26, 38), 92); s.n('t', q9, n - q9, (69, 70, 74, 75), 76); s.schwellen('t', (0, .5), (q9, .4), (q1, .7), (n, 1)); s.n('u', q1, n - q1, (57, 62, 63, 68), 84)

    s = st('kein_empfang', (522, 'ende', .2), (601, 0), 104, lufs=-27, hall=.14, raum='zimmer', hart=True); s.spur('b', 'ebass', 112, 0); s.null_am('b', 522, 'ende', .22, (50, 45, 41), .17, 84, .7)

    # =================================================== 6 · Der vergessene König
    s = st('tor', (601, 0), (605, 0), 58, lufs=-20, hall=.58, raum='weite')                                      # Malzars Thema: D–Es–D–A in Orgel und Chor
    h = s.ziel('Dm Es/D Dm A'.split(), ((604, 0, 0), 'Dm')); viele(s, ('o', 'orgel', 104, 0), ('u', 'chor', 108, 0), ('k', 'kontrabass', 116, .1), ('p', 'pauke', 108, -.1), ('ps', 'posaune', 100, .25), ('s', 'streicher', 92, -.2), ('g', 'glocken', 92, .3))
    s.flaeche('o', h, 57, 76); s.flaeche('u', h, 64, 78); s.flaeche('s', h, 60, 62); s.bass('k', h, 2, vel=92); q = s.beat(602); r = s.beat(604); s.schwellen('u', (0, .2), (q, 1), (r, .5), (s.beats, .5)); s.schwellen('o', (0, .35), (q, 1), (r, .5), (s.beats, .6))
    for k in range(0, s.takte): s.n('p', k * 4, 1.5, 38, 96); s.n('p', k * 4 + 2.75, .8, 38, 62)
    for k in (max(1, s.takt(602)), max(2, s.takt(603) + 1)): [s.n('ps', k * 4 + b, d, (x, x - 12), 92) for b, d, x in ((0, 1.9, 50), (2, .9, 51), (3, .9, 50), (4, 3.2, 45)) if k * 4 + b < r]
    [s.n('g', s.beat(x), 4, 50, 78) for x in (602, 603)]

    s = st('trotz', (605, 0), (608, plan.EXPL_608), 138, lufs=-21, hall=.32, raum='halle', hart=True); h = s.ziel('B B Gm Es B F Gm F'.split(), (s.takte - 1, 'F')); viele(s, ('t', 'trompete', 104, .2), ('o', 'streicher', 98, -.2), ('k', 'kontrabass', 108, .1), ('h', 'horn', 98, -.3), ('tk', 'taiko', 108, 0), ('c', 'chor', 96, 0)); treiben(s, 'o', h, 62, vel=78, schritt=.25); s.bass('k', h, 3, VOLL, 90); trommeln(s, 'tk', 40, vel=90); s.flaeche('h', h, 57, 70); q = s.beat(606)
    [s.n('t', q + b, d, x, 100) for b, d, x in ((0, .7, 65), (.75, .2, 65), (1, .9, 70), (2, .9, 74), (3, .9, 77), (4, 2.5, 82))]; s.flaeche('c', h, 67, 80, int(q // 4)); s.schwellen('c', (q, .2), (s.beats, 1))

    s = st('rauch', (608, plan.EXPL_608, 1.6), (610, .6), 60, lufs=-31, hall=.5, raum='weite', hart=True); viele(s, ('v', 'geige', 88, .2), ('t', 'trompete', 80, -.2)); s.n('v', .5, s.beats, 86, 46); s.akzent('t', 609, 'ende', -.1, 70, .16, 70)

    s = st('enttaeuschend', (610, .6), (612, plan.SCHNIPP_612), 60, lufs=-25, hall=.58, raum='weite', hart=True); n = s.beats; viele(s, ('o', 'orgel', 104, 0), ('k', 'kontrabass', 110, 0)); s.n('o', .3, n, (38, 50, 51), 72); s.n('k', .3, n, 26, 80)

    s = st('speere', (612, plan.SCHNIPP_612, .3), (615, plan.HIEB_615), 152, lufs=-20, hall=.34, raum='halle', hart=True); h = 'Hm Hm G Em Hm C Fis Fis'.split(); viele(s, ('o', 'streicher', 102, -.25), ('v', 'geige', 92, .3), ('k', 'kontrabass', 112, .1), ('b', 'blech', 98, .2), ('tk', 'taiko', 114, 0), ('u', 'chor', 96, 0), ('c', 'celesta', 92, -.3)); q = s.takt(614, plan.BRECHEN_614); treiben(s, 'o', h, 60, vel=90, schritt=.25); treiben(s, 'v', h, 74, 0, q, 70, .5); s.bass('k', h, 3, ((0, .9, 0, 1), (1.5, .4, 0, .8), (2.5, .9, 7, .9)), 94); trommeln(s, 'tk', 40, vel=104, muster=(0, .75, 1.5, 2.5, 3.25)); s.brechung('c', h, 78, (4, 3, 2, 1, 0, 1, 2, 3), .25, .6, 60, s.takt(614), q); s.flaeche('u', h, 64, 78, q); s.flaeche('b', h, 58, 84, q); s.schwellen('u', (q * 4, .4), (s.beats, 1))

    s = st('klinge', (615, plan.HIEB_615), (616, plan.SCHLAG_616), 52, lufs=-20, hall=.6, raum='weite', hart=True); n = s.beats; viele(s, ('u', 'chor', 112, 0), ('s', 'tremolo', 100, -.2), ('k', 'kontrabass', 110, 0), ('p', 'pauke', 104, 0), ('v', 'geige', 92, .2)); s.n('u', 0, n + 1, (57, 62, 65, 69), 82); s.n('s', 0, n + 1, (69, 74, 76), 78); s.n('v', 0, n + 1, 86, 66); s.n('k', 0, n + 1, (26, 38), 88); [s.schwellen(x, (0, .25), (n, 1)) for x in ('u', 's', 'v')]; [s.n('p', b, .8, 38, 70 + 40 * b / max(1, n)) for b in np.arange(0, n, .5)]

    s = st('tasche', (618, 'ende', .12), (701, 0), 104, lufs=-23, hall=.14, raum='zimmer', klang_aus=.6); s.spur('b', 'ebass', 116, 0); s.null_am('b', 618, 'ende', .14, (50, 45, 41), .15, 94, .7); s.schnips_am(618, 'ende', .60, 1.1)

    # =================================================== 7 · Die wahre Kraft
    def cool(s, h, ab=0, bis=None, laut=1.):
        """Der Groove als Heldenstück: Bass und Schnipsen, dazu Blechstöße und Orgel."""
        bis = s.takte if bis is None else bis; viele(s, ('b', 'ebass', 116, 0), ('bl', 'blech', 96, .2), ('o', 'orgel', 84, -.2), ('d', 'besen', 92, .1), ('k', 'kontrabass', 92, 0)); s.groove('b', h, ab, bis, 96 * laut); v = None
        for k in range(ab, bis): v = lage(akkord(h[k % len(h)])[1], 62, v); [s.n('bl', k * 4 + b, .18, v, 84 * laut) for b in ((1.5,) if k % 2 == 0 else (1.5, 3.25, 3.5))]; s.n('o', k * 4, 3.9, v, 50 * laut); [s.n('d', k * 4 + b + (.08 if b % 1 else 0), .1, x, w * laut) for b, x, w in ((0, 36, 84), (1, 38, 62), (2.5, 36, 76), (3, 38, 66), *[(c, 42, 48) for c in np.arange(0, 4, .5)])]
    K4 = 'Dm7 Dm7 B A7'.split()
    s = st('zerren', (701, 0), (704, plan.BRUCH_704), 104, lufs=-21.5, hall=.2, raum='halle', hart=True, genau=True); cool(s, K4); s.pause(703, 0, -.15, (703, 'ende', .1))

    s = st('was_bist_du', (704, plan.BRUCH_704, .5), (706, 0), 60, lufs=-25, hall=.5, raum='weite', hart=True); n = s.beats; viele(s, ('t', 'tremolo', 96, -.2), ('o', 'orgel', 88, 0), ('k', 'kontrabass', 106, 0)); s.n('t', 0, n, (57, 62, 63), 72); s.n('o', 0, n, (38, 50, 51), 62); s.n('k', 0, n, 26, 80); s.schwellen('t', (0, .3), (n, 1))

    s = st('ein_schueler', (706, 0), (706, 'bis'), 104, lufs=-27, hall=.2, raum='zimmer', hart=True, genau=True); s.spur('b', 'ebass', 112, 0); s.groove('b', ['Dm7'], vel=80); s.pause(706, 's1', -.35, (706, 's1', .0))

    s = st('tausend_schwerter', (707, 0), (710, plan.STEHT_710), 146, lufs=-18, hall=.4, raum='weite', hart=True); h = 'Dm Dm B C Gm Gm Es A'.split(); viele(s, ('c', 'chor', 114, 0), ('o', 'streicher', 102, -.25), ('k', 'kontrabass', 116, .1), ('b', 'blech', 106, .2), ('p', 'posaune', 104, .3), ('tk', 'taiko', 120, 0), ('g', 'schlag', 92, 0), ('or', 'orgel', 96, 0), ('h', 'horn', 108, -.3))
    s.flaeche('c', h, 66, 90); s.flaeche('or', h, 57, 76); treiben(s, 'o', h, 60, vel=90, schritt=.25); s.bass('k', h, 2, VOLL, 98); trommeln(s, 'tk', 40, vel=110, muster=(0, .75, 1.5, 2, 2.75, 3.5)); s.schwellen('c', (0, .3), (s.beat(708), 1), (s.beats, 1)); [s.n('g', s.beat(*x), 4, 49, 108) for x in ((708, 0), (709, 0))]; s.null('h', s.beat(707, ('teil', .3)), okt=4, schritt=1.5, vel=104); s.null('p', s.beat(709) + .5, okt=3, schritt=1.5, vel=110)

    s = st('weggeschoben', (711, plan.TING_711, .35), (713, 0), 104, lufs=-27, hall=.16, raum='zimmer', hart=True, genau=True); s.spur('b', 'ebass', 112, 0); s.groove('b', ['Dm7', 'Dm7'], vel=82); s.pause(712, 0, -.1, (712, 'bis', 1))

    s = st('vernichten', (713, 0), (714, plan.WEG_714), 132, lufs=-19, hall=.46, raum='weite', hart=True); h = 'Dm Es Fm Ges G As'.replace('Ges', 'Gesm').replace('G ', 'Gm ').split(); viele(s, ('o', 'orgel', 112, 0), ('u', 'chor', 112, 0), ('s', 'streicher', 100, -.2), ('k', 'kontrabass', 116, .1), ('tk', 'taiko', 112, 0), ('b', 'blech', 100, .2)); s.flaeche('o', h, 58, 88); s.flaeche('u', h, 65, 88); treiben(s, 's', h, 62, vel=88, schritt=.25); s.bass('k', h, 2, VOLL, 96); trommeln(s, 'tk', 40, vel=104); s.flaeche('b', h, 58, 80); [s.schwellen(x, (0, .45), (s.beats, 1)) for x in ('o', 'u', 'b')]

    s = st('auf_den_knien', (715, plan.NACH_715), (716, 0), 60, lufs=-30, hall=.5, raum='weite'); s.spur('c', 'celesta', 100, .1); s.null_am('c', 715, plan.NACH_715, .1, (86, 81, 77), .38, 66, 2.)

    s = st('unsterblich', (716, 0), (716, 'ende', .08), 92, lufs=-21, hall=.5, raum='weite', hart=True); h = s.ziel('Dm Es/D Dm B Gm Es A A'.split(), (s.takte - 1, 'A')); viele(s, ('o', 'orgel', 108, 0), ('u', 'chor', 104, 0), ('s', 'streicher', 96, -.2), ('k', 'kontrabass', 112, .1), ('p', 'pauke', 108, 0), ('ps', 'posaune', 96, .3)); s.flaeche('o', h, 57, 78); s.flaeche('u', h, 64, 78); treiben(s, 's', h, 60, vel=72); s.bass('k', h, 2, VOLL, 88); [s.n('p', k * 4, 1, 38, 96) for k in range(s.takte)]; s.schwellen('u', (0, .4), (s.beats, 1)); q = s.takt(716, 's2') * 4; [s.n('ps', q + b, d, (x, x - 12), 88) for b, d, x in ((0, 1.9, 50), (2, .9, 51), (3, .9, 50), (4, 2.5, 45))]

    s = st('glocke', (719, plan.GLOCKE_719, .9), (722, 0), 66, lufs=-19.5, hall=.6, raum='weite')                # das Heldenstück nach dem Glockenschlag
    h = s.ziel('Dm B F C Gm B Asus A'.split(), ((720, 0, 0), 'Gm'), ((721, 0, 0), 'B'), (s.takte - 1, 'A')); viele(s, ('u', 'chor', 112, 0), ('s', 'streicher', 106, -.15), ('h', 'horn', 112, -.25), ('k', 'kontrabass', 114, .1), ('p', 'pauke', 108, 0), ('hf', 'harfe', 96, .3), ('b', 'posaune', 92, .25)); s.flaeche('u', h, 66, 84); s.flaeche('s', h, 64, 80); s.bass('k', h, 2, vel=92); s.bass('b', h, 3, vel=70); s.brechung('hf', h, 66, (0, 1, 2, 3, 4, 5, 4, 3), .5, 1.2, 62); q = s.beat(720)
    s.null('h', .5, okt=4, schritt=1, vel=108); [s.n('p', k * 4, 1.5, 38, 100) for k in range(s.takte)]; [s.schwellen(x, (0, 1), (max(1, q - .5), 1), (q + .5, .45), (s.beats, .6)) for x in ('u', 's', 'h', 'b')]

    s = st('schoepfer', (722, 0), (725, 'bis', -.25), 56, lufs=-24, hall=.62, raum='weite', hart=True)           # ehrfürchtig. Auf „Schöpfer“ erklingt der fehlende Ton
    a = s.beat(725, 'Schöpfer'); h = s.ziel('Gm Es B F/A'.split(), ((723, 0, 0), 'B'), ((724, 0, 0), 'Gm'), ((725, 0, -.3), 'A')); q = int(s.beat(725) // 4); viele(s, ('u', 'chor', 108, 0), ('s', 'leise_streicher', 104, 0), ('v', 'cello', 104, .25), ('h', 'harfe', 96, -.3), ('k', 'kontrabass', 116, .1), ('hn', 'horn', 104, -.2), ('o', 'orgel', 92, 0), ('p', 'pauke', 100, 0))
    s.flaeche('u', h, 64, 62, 0, max(1, q)); s.flaeche('s', h, 60, 64, 0, max(1, q)); s.bass('v', h, 3, vel=70, bis=max(1, q)); s.brechung('h', h, 67, (0, None, 1, None, 2, None, 3, None), .5, 2, 56, 0, max(1, q)); [s.n('hn', max(0, a - 3.6) + i * 1.2, 1.15, (x, x - 12), 92) for i, x in enumerate((62, 57, 53))]
    e = s.beats - a + .5; s.n('k', a, e, (26, 38), 112); s.n('hn', a, e, (50, 57), 84); s.n('u', a, e, (50, 57, 62, 66, 69), 92); s.n('s', a, e, (50, 57, 62, 66, 74), 86); s.n('o', a, e, (38, 50, 57), 76); s.n('p', a, 2, 38, 104)

    s = st('dein_was', (726, 'ende', .25), (801, 0), 90, lufs=-29, hall=.2, raum='zimmer'); s.spur('z', 'zupf', 104, .1); s.null_am('z', 726, 'ende', .27, (62, 57, 53), .16, 70, .6)

    # =================================================== 8 · Die verbotene Wahrheit
    s = st('legende', (801, 0), (802, 'ende', .55), 69, lufs=-23.5, hall=.56, raum='weite', hart=True); h = s.ziel('D G/D Hm A F C B C'.split(), ((802, 0, 0), 'B'), (s.takte - 1, 'D')); viele(s, ('u', 'chor', 104, 0), ('h', 'harfe', 100, -.3), ('v', 'cello', 104, .25), ('s', 'leise_streicher', 100, 0), ('k', 'kontrabass', 104, .1), ('hn', 'horn', 96, -.2), ('p', 'pauke', 96, 0)); s.flaeche('s', h, 61, 62); s.flaeche('u', h, 65, 66); s.brechung('h', h, 66, (0, 1, 2, 3, 4, 3, 2, 1), .5, 1.5, 56); s.bass('k', h, 2, vel=72); q = s.takt(802); s.schwellen('u', (0, .3), (q * 4, .5), (s.beats, 1)); s.flaeche('hn', h, 57, 70, q); s.n('p', (s.takte - 1) * 4, 3, 38, 96); [s.n('v', k * 4 + b, d, x, 76) for k in range(0, q, 2) for b, d, x in ((0, 1.9, 62), (2, 1.9, 66), (4, 2.9, 64), (7, .9, 62))]

    s = st('genommen', (804, 0), (806, plan.KETTEN_806), 60, lufs=-26.5, hall=.5, raum='weite', hart=True); h = s.ziel('Gm Dm/F Es Asus'.split(), (s.takte - 1, 'A')); viele(s, ('v', 'cello', 104, .2), ('s', 'leise_streicher', 92, 0), ('k', 'klavier', 88, -.2)); s.flaeche('s', h, 58, 50); s.null('v', 1, 'G', okt=3, schritt=1.5, vel=76); s.null('k', s.beat(805, 'ende', .15), okt=4, schritt=.6, vel=58, lang=1.5)

    def ketten(s, ab=0, v=1.):
        h = 'Dm Dm Es Es Dm Dm Fm A'.split(); viele(s, ('o', 'streicher', 102, -.2), ('k', 'kontrabass', 114, .1), ('b', 'blech', 104, .2), ('u', 'chor', 104, 0), ('tk', 'taiko', 114, 0), ('t', 'tremolo', 88, .3)); treiben(s, 'o', h, 58, ab, vel=90 * v, schritt=.25); s.bass('k', h, 2, VOLL, 96 * v, ab); trommeln(s, 'tk', 40, ab, vel=102 * v, muster=(0, .75, 1.5, 2.5, 3.25)); s.flaeche('u', h, 64, 84 * v, ab); [s.n('b', k * 4 + b, .5, (x, x + 6), 88 * v) for k in range(ab, s.takte) for b, x in ((0, 50), (2, 51))]; s.n('t', ab * 4, s.beats, (74, 75), 66 * v)
    s = st('loeschung', (806, plan.KETTEN_806), (809, 'ende', .36), 140, lufs=-20, hall=.38, raum='halle', hart=True); ketten(s)
    s = st('es_hilft_nicht', (809, 'ende', .36), (811, plan.FENSTER_811), 148, lufs=-19, hall=.4, raum='halle', hart=True); ketten(s, 0, 1.06); s.n('b', 0, 1.5, (38, 50, 56, 62), 112)      # Kael lehnt ab, und zum ersten Mal spielt die Musik einfach weiter, nur lauter

    s = st('verweigert', (811, plan.FENSTER_811), (813, 0), 60, lufs=-23, hall=.56, raum='weite'); n = s.beats; q = s.beat(812); viele(s, ('k', 'kontrabass', 116, 0), ('o', 'orgel', 92, 0), ('u', 'uh', 92, .1), ('p', 'pauke', 108, 0), ('kl', 'klavier', 92, -.2), ('t', 'tremolo', 84, .2)); s.n('p', 0, 3, 26, 116); s.n('k', 0, n, (26, 38), 88); s.n('o', 0, q, (50, 51, 56), 66); s.n('u', .5, n, (57, 58, 62), 56); s.n('t', 0, q, (68, 69), 64); s.null('kl', q + .5, okt=4, schritt=1, vel=66, lang=1.5)

    s = st('abschied', (813, 0), (815, 'bis', -.2), 58, lufs=-23.5, hall=.6, raum='weite'); h = s.ziel('Gm Es B F/A Gm Es Cm D'.replace('Cm', 'Cm').split(), ((815, 0, 0), 'Gm'), (s.takte - 1, 'Dm')); q = s.beat(815); viele(s, ('v', 'cello', 110, .2), ('s', 'streicher', 92, 0), ('u', 'chor', 96, 0), ('h', 'harfe', 100, -.3), ('k', 'kontrabass', 100, .1), ('c', 'celesta', 92, .3)); s.flaeche('s', h, 62, 64); s.flaeche('u', h, 65, 58); s.bass('k', h, 2, vel=68); s.brechung('h', h, 67, (0, 1, 2, 3, 4, 5, 6, 7), .5, 1.4, 58, s.takt(815)); [s.n('v', b, d, x, 88) for b, d, x in ((0, 1.9, 62), (2, .9, 60), (3, .9, 58), (4, 2.9, 55), (7, .9, 58), (8, 2, 57)) if b < q]; s.schwellen('u', (0, .3), (q, 1), (s.beats, .1)); s.schwellen('s', (0, .6), (q, 1), (s.beats, .1)); s.null('c', q + 1, okt=5, schritt=1, vel=66, lang=2)

    s = st('hoeherer', (816, 'ende', .05), (901, plan.BLITZ_901), 60, lufs=-27, hall=.5, raum='weite'); s.spur('k', 'kontrabass', 112, 0); s.spur('u', 'uh', 88, 0); s.n('k', 0, s.beats, (26, 33), 84); s.n('u', 0, s.beats, (50, 51), 56)

    # =================================================== 9 · Der zwölfte Thron
    s = st('retter', (901, plan.BLITZ_901, .6), (903, 0), 112, lufs=-25, hall=.3, raum='halle'); h = s.ziel('G G C D'.split(), (s.takte - 1, 'D')); viele(s, ('o', 'streicher', 92, -.1), ('k', 'kontrabass', 96, .1), ('h', 'horn', 84, -.3)); treiben(s, 'o', h, 62, vel=62); s.bass('k', h, 3, VOLL, 74); s.flaeche('h', h, 57, 54); s.schwellen('o', (0, .2), (s.beats * .5, 1), (s.beats, 1))

    s = st('jubel', (903, 's1' if len(u.e[903]['saetze']) > 1 else 0), (906, 0), 116, lufs=-22, hall=.34, raum='halle'); h = s.ziel('B F/A Gm Es B/D Es F F'.split(), ((905, 0, 0), 'Besm' if 0 else 'Bm')); q = s.beat(904); r = s.beat(904, 'ende', .9)      # Jubel, darunter ein Bass, der einen halben Ton zu tief liegt
    viele(s, ('t', 'trompete', 100, .2), ('h', 'horn', 96, -.25), ('s', 'streicher', 98, 0), ('k', 'kontrabass', 108, .1), ('p', 'pauke', 96, 0), ('g', 'schlag', 84, 0), ('tr', 'tremolo', 92, -.2), ('f', 'cello', 104, .2)); e = int(np.ceil(r / 4)); s.flaeche('s', h, 64, 66, 0, e); s.flaeche('h', h, 57, 60, 0, e); [s.n('t', q + b, d, x, 94) for b, d, x in ((0, .7, 65), (.75, .2, 65), (1, .9, 70), (2, .9, 74), (3, 2.2, 77))]; [s.n('g', b, .1, 38, 50) for b in np.arange(q, r, .5)]; s.n('p', q, 1, 46, 88); s.n('f', max(0, q), s.beats - q, (33, 45), 84); s.n('k', r, s.beats - r, (33, 45), 84); s.n('tr', r, s.beats - r, (57, 58, 65, 70), 64); [s.schwellen(x, (0, .8), (q, 1), (r, .8), (min(s.beats, r + 3), .1), (s.beats + .5, 0)) for x in ('s', 'h')]

    s = st('splitter', (906, 'ende', .1), (909, 0), 66, lufs=-25, hall=.5, raum='weite'); h = s.ziel('Gm Es Hm Gm'.split(), ((907, ('teil', plan.BLITZ_907), 0), 'Es'), ((908, 0, 0), 'Gm')); viele(s, ('k', 'klavier', 96, -.1), ('s', 'leise_streicher', 84, 0), ('c', 'celesta', 92, .3), ('u', 'chor', 96, 0), ('p', 'pauke', 96, 0), ('v', 'cello', 88, .2)); s.brechung('k', h, 64, (0, None, 2, None, 1, None, 2, None), .5, 1.4, 54); s.flaeche('s', h, 58, 46); a = s.beat(907, ('teil', plan.BLITZ_907)); s.n('u', a, 3, (50, 57, 62, 65, 69), 88); s.n('p', a, 2, 38, 100); s.null('c', a + .3, okt=6, schritt=.5, vel=74, lang=2); q = s.beat(908, 'ende', .1); s.null('v', q, okt=3, schritt=.6, vel=70, lang=1.2)

    s = st('himmel', (909, 0), (915, 0), 54, lufs=-24, hall=.66, raum='weite')                                    # schön und eiskalt
    h = s.ziel('D#4 A/D Es/D D5'.split(), ((910, 0, 0), 'D5'), ((911, 0, 0), 'Es/D'), ((913, 0, 0), 'Gm'), ((914, 0, 0), 'Es')); viele(s, ('u', 'chor', 104, 0), ('uh', 'uh', 92, .2), ('s', 'streicher', 92, -.1), ('o', 'orgel', 84, 0), ('g', 'glock', 80, .35), ('h', 'harfe', 92, -.35), ('k', 'kontrabass', 112, .1), ('p', 'pauke', 96, 0)); s.flaeche('u', h, 70, 66); s.flaeche('s', h, 74, 52); s.flaeche('o', h, 57, 48); s.bass('k', h, 2, vel=72); q = s.beat(910); s.brechung('h', h, 72, (0, 2, 4, 6, 7, 5, 3, 1), .5, 2, 54, 0, max(1, int(q // 4) + 1)); s.schwellen('u', (0, .6), (max(1, q - 1), 1), (q + 1, .4), (s.beats, .7)); [s.n('p', i * q / 12, .8, 38, 66 + 3 * i) for i in range(12)]; [s.n('g', i * .5, 2, x, 50) for i, x in enumerate((98, 93, 92, 86))]

    s = st('zwoelfter_thron', (915, 0), (916, plan.KETTE_916), 66, lufs=-19.5, hall=.56, raum='weite', hart=True); n = s.beats; h = s.ziel('Dm B Gm A'.split(), (s.takte - 1, 'A')); viele(s, ('u', 'chor', 114, 0), ('s', 'streicher', 106, -.2), ('h', 'horn', 112, -.25), ('k', 'kontrabass', 116, .1), ('tk', 'taiko', 110, 0), ('o', 'orgel', 100, 0), ('t', 'tremolo', 92, .3), ('b', 'blech', 100, .2)); s.flaeche('u', h, 66, 86); s.flaeche('s', h, 62, 82); s.flaeche('o', h, 57, 70); s.bass('k', h, 2, vel=94); s.null('h', 1, okt=4, schritt=1, vel=104); s.null('h', max(5, s.beat(915, plan.SCHRIFT_915)), okt=4, schritt=1, vel=112); s.n('t', 0, n, (74, 75, 81), 72); s.flaeche('b', h, 58, 80, s.takte // 2); [s.n('tk', b, .5, 40, 70 + 44 * b / n) for b in np.arange(0, n, 1)]; [s.schwellen(x, (0, .3), (n, 1)) for x in ('u', 's', 't', 'o', 'b')]

    s = st('null', (917, 'ende', .15), (u.plan[-1]['nr'], 'bis'), 60, lufs=-27, hall=.66, raum='weite', klang_aus=3.5); viele(s, ('c', 'celesta', 104, .1), ('k', 'klavier', 92, -.1)); s.null_am('c', 917, 'ende', .25, (86, 81, 77), .62, 76, 2.5); s.null_am('k', 917, 'ende', .25, (62, 57, 53), .62, 60, 2.5)      # drei Töne, und der letzte fehlt
    return L
