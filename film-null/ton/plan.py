"""Geräuschplan: was wann wo klingt. Alles hängt an Nummern, Wörtern und Anteilen, nie an festen Filmsekunden.
GRUND: (von, bis, Geräusch, Pegel, Raum, Werte)     Klangteppiche zwischen zwei Ankern
G:     (Nummer, Anker, Versatz, Geräusch, Pegel, Ort −1…1, Raum, Werte)     einzelne Geräusche
Werte: s=A(...) heißt „klingt bis zu diesem Anker“, im_satz=1 lässt das Geräusch weg, wenn es erst nach dem Satz käme.
Pegel ist die lauteste Zehntelsekunde in dB (die Stimme liegt dort bei etwa −15). STILLE: in diesen Spannen ist alles außer der Stimme null.
Die Zeitpunkte gleich hier oben sind die Stellen, an denen das Bild den Takt angibt. Musik und Geräusche holen sie sich von hier: wird eine Szene anders, nur hier ändern."""
A = lambda nr, anker=0, dt=0.: (nr, anker, dt)
V = lambda x: ('teil', x)            # Anteil der Stelle

# ------------------------------------------------------------ Zeitpunkte aus den Szenen
RASCHELN_104 = .25          # Chipstüte
ABGELEHNT = ('teil', .80)   # 109: auf diesem Anteil ist der Strahl weg (das Wort ist gesagt)
NACH_110 = V(.62)           # so lange ist es ganz still, dann setzt etwas ganz Kleines ein
TITEL_113 = V(.28)
HAND_207 = V(.86); SAEULE = V(.06)
HAND_218 = V(.10); FEHLER_219 = V(.22); MELDUNG_219 = V(.52)
WURF_308 = V(.12); WEG_308 = V(.62); WURF_310 = V(.05); WEG_310 = V(.45)
EIS_313 = V(.10)
FENSTER_403 = V(.06); BRUCH_406 = V(.05); UHR_406 = V(.45); FENSTER_407 = V(.06); WARNUNG_408 = V(.05); FALL_410 = V(.35); AUGE_412 = V(.62)
HANDY_514 = V(.72); BEBEN_516 = V(.04); PORTAL_WEG_516 = V(.40); ROT_516 = V(.58)
RAENGE_518 = (.04, .22, .40, .58, .76)
FENSTER_603 = V(.18); EXPL_608 = V(.03); SCHNIPP_612 = V(.22); WAND_612 = V(.42)
SPEERE_614 = V(.18); BRECHEN_614 = V(.62); HIEB_615 = V(.50); SAUS_615 = V(.86); SCHLAG_616 = V(.03)
BRUCH_704 = V(.12); SPRUNG_704 = V(.50); STURM_709 = V(.12)
STEHT_710 = 'lehne'; WEG_714 = 'Energie'          # auf diesem Wort ist alles weg, der Rest des Satzes fällt schon in die Stille
TING_711 = V(.66); FALLEN_711 = V(.80); NACH_715 = V(.62)
GLOCKE_719 = V(.14); RISSE_719 = V(.34); KRONE_719 = V(.70)
GRIFF_723 = V(.30); KNIE_723 = V(.60)
KETTEN_806 = V(.08); FENSTER_811 = V(.05)
SPLITTER_815 = V(.84); BLITZ_901 = V(.05)
SPLITTER_907 = V(.12); BLITZ_907 = .46
RISS_915 = V(.72); KETTE_916 = V(.12)

STILLE = [
    (A(109, ABGELEHNT), A(110, NACH_110)), (A(405, 'ende', .0), A(406, BRUCH_406)),
    (A(308, WEG_308, .02), A(309, 0)), (A(310, WEG_310, .02), A(310, WEG_310, .5)),
    (A(616, SCHLAG_616, 2.0), A(617, 0)) if 0 else (A(615, SAUS_615, .30), A(616, SCHLAG_616)),
    (A(710, STEHT_710), A(711, TING_711)), (A(714, WEG_714), A(715, NACH_715)), (A(718, 'ende'), A(719, GLOCKE_719)),
    (A(717, 0), A(718, 0)),            # 809: dieselbe Geste, aber diesmal hört nichts auf. Darum steht sie hier nicht
]

GRUND = [
    # 1 Eine zerstörte Welt
    (A(101), A(109, ABGELEHNT), 'brand', -27, 'aussen', {}), (A(101), A(109, ABGELEHNT), 'wind', -36, 'weite', dict(hoehe=240, heul=.4)), (A(110, NACH_110), A(113), 'wind', -42, 'weite', dict(hoehe=220, heul=.2)),
    # 2 Die Erweckung
    (A(205), A(208), 'raunen', -29, 'halle', dict(n=34)), (A(205), A(219, FEHLER_219), 'kristallschweben', -38, 'halle', {}), (A(210), A(212), 'raunen', -31, 'halle', dict(n=34)), (A(212), A(213), 'raunen', -36, 'halle', dict(n=20)), (A(215), A(218, HAND_218), 'raunen', -35, 'halle', dict(n=20)), (A(213, .5), A(301), 'raumton', -43, 'halle', dict(f=240)),
    # 3 Schulhof
    (A(301), A(401), 'raumton', -41, 'aussen', dict(f=600)), (A(301), A(307), 'raunen', -33, 'aussen', dict(n=16)), (A(311), A(312), 'raunen', -39, 'aussen', dict(n=10)),
    # 4 Zimmer
    (A(401), A(406, BRUCH_406), 'raumton', -43, 'zimmer', dict(f=220)), (A(401, .4), A(405, 'ende'), 'ticken', -37, 'zimmer', dict(takt=1.)), (A(406, BRUCH_406, .5), A(410, FALL_410), 'schwebe', -28, 'weite', {}), (A(410, FALL_410, .6), A(412), 'ticken', -36, 'zimmer', dict(takt=1.)), (A(410, FALL_410, .3), A(413), 'raumton', -43, 'zimmer', dict(f=200)),
    # 5 Portal und Höhle
    (A(501), A(512), 'portal', -35, 'aussen', {}), (A(501), A(506), 'raunen', -36, 'aussen', dict(n=14)), (A(512), A(513), 'portal', -24, 'weite', {}), (A(513), A(601), 'raumton', -38, 'mine', dict(f=150)), (A(513), A(516), 'tropfen', -35, 'mine', {}), (A(513), A(516), 'kristallschweben', -40, 'mine', {}), (A(516, BEBEN_516), A(519), 'grollen', -29, 'mine', dict(dunkel=90)), (A(519), A(522), 'grollen', -33, 'mine', dict(dunkel=80)),
    # 6 Thronsaal
    (A(601), A(615, HIEB_615), 'schwarzfeuer', -32, 'mine', {}), (A(601), A(615, HIEB_615), 'raumton', -38, 'mine', dict(f=110)), (A(617), A(619 if 0 else 618, 'bis'), 'raumton', -42, 'mine', dict(f=110)),
    # 7
    (A(701), A(710, STEHT_710), 'schwarzfeuer', -33, 'mine', {}), (A(711, TING_711), A(714, WEG_714), 'raumton', -40, 'mine', dict(f=120)), (A(715, NACH_715), A(717), 'raumton', -40, 'mine', dict(f=120)), (A(719, GLOCKE_719, 1.2), A(722), 'grollen', -32, 'weite', dict(dunkel=70)), (A(722), A(806), 'raumton', -42, 'mine', dict(f=110)),
    # 8
    (A(806, KETTEN_806), A(811), 'grollen', -26, 'mine', dict(dunkel=100)), (A(811), A(901), 'raumton', -41, 'mine', dict(f=110)),
    # 9
    (A(901, BLITZ_901, .5), A(909), 'raumton', -41, 'aussen', dict(f=500)), (A(901, BLITZ_901, .6), A(905, .3), 'raunen', -31, 'aussen', dict(n=26)), (A(905), A(908), 'raunen', -38, 'aussen', dict(n=14)), (A(909), A(916, KETTE_916), 'wind', -28, 'weite', dict(hoehe=330, heul=.5)),
]

G = [
    # =================================================== 1 Eine zerstörte Welt
    (101, 0, 0, 'explosion', -17, -.5, 'weite', dict(s=3.5, gross=.8)), (101, V(.28), 0, 'truemmer', -25, .5, 'aussen', dict(s=2.5)), (101, V(.10), 0, 'wischer', -25, 0, 'weite', dict(s=1.6, tief_=120, hoch_=700)), (101, V(.58), 0, 'monsteratem', -20, .1, 'weite', dict(s=2.2)), (101, V(.62), 0, 'monsterschritt', -13, 0, 'weite', {}), (101, V(.86), 0, 'monsterschritt', -15, .2, 'weite', {}),
    (102, 'ende', -.1, 'monsteratem', -27, 0, 'weite', dict(s=1.4)), (103, 0, .3, 'truemmer', -30, -.5, 'aussen', dict(s=2., saat=2)),
    (104, RASCHELN_104, 0, 'chipstuete', -19, .15, 'nah', dict(s=1.2)), (105, 'ende', .06, 'knuspern', -19, .1, 'nah', dict(s=.5, saat=2)), (106, 0, .05, 'monsteratem', -24, -.1, 'weite', dict(s=1.4, f=31)), (106, V(.3), 0, 'truemmer', -24, -.3, 'aussen', dict(s=1.2, saat=4)),
    (107, 0, .0, 'tiefschlag', -18, 0, 'weite', {}), (107, 'ende', -.05, 'biest', -13, 0, 'weite', dict(s=1.8)), (108, 0, 0, 'aufladen', -16, 0, 'weite', dict(s=1.2)), (108, 1.15, 0, 'tiefschlag', -10, 0, 'weite', {}), (108, 1.2, 0, 'strahl', -13, 0, 'weite', dict(s=A(109, ABGELEHNT))), (108, V(.36), 0, 'explosion', -13, -.6, 'weite', dict(s=3.)), (108, V(.48), 0, 'druckwelle', -14, 0, 'weite', {}), (108, V(.60), 0, 'explosion', -15, .6, 'weite', dict(s=3., gross=.8)), (108, V(.55), 0, 'truemmer', -18, .3, 'aussen', dict(s=3., dicht=1.6)),
    (110, NACH_110, .02, 'chip_faellt', -25, .15, 'nah', {}), (111, 'ende', .0, 'truemmer', -30, -.2, 'aussen', dict(s=1., saat=6)), (112, 's1', -.62, 'chipstuete', -28, .15, 'nah', dict(s=.5, saat=3)), (112, 'ende', .14, 'knuspern', -18, .1, 'nah', dict(s=.9, saat=4)), (113, TITEL_113, 0, 'tiefschlag', -13, 0, 'weite', {}),
    # =================================================== 2 Die Erweckung
    (201, 0, .2, 'glitzern', -33, 0, 'weite', dict(s=2.5, dichte=5)), (202, 'System', -.1, 'system', -25, .3, 'halle', {}), (203, 0, .1, 'system', -28, -.4, 'halle', dict(art=3)), (203, 's1', 0, 'system', -25, .3, 'halle', {}), (203, 's1', .1, 'glitzern', -30, .3, 'weite', dict(s=1.3, dichte=12)), (204, 'zerstören', -.5, 'explosion', -23, 0, 'weite', dict(s=3.)),
    (205, 0, 0, 'wischer', -24, 0, 'weite', dict(s=1.4, tief_=150, hoch_=900)), (205, V(.35), 0, 'kristall', -26, 0, 'halle', dict(s=3., f=587.3)), (206, 'ende', .0, 'jubel', -17, 0, 'halle', dict(s=3.6, n=44)), (207, V(.15), 0, 'schritte', -28, .1, 'halle', dict(s=1.8, rate=1.9)), (207, HAND_207, 0, 'kristall', -21, 0, 'halle', dict(s=2.5, f=880.)), (207, HAND_207, -.2, 'einsaugen', -22, 0, 'halle', dict(s=.55)),
    (208, SAEULE, 0, 'lichtsaeule', -12, 0, 'weite', dict(s=3.5)), (208, SAEULE, .1, 'beben', -19, 0, 'halle', dict(s=2.8)), (208, V(.30), 0, 'staunen', -20, 0, 'halle', dict(s=2., n=44)), (209, 0, -.28, 'system', -21, 0, 'halle', {}), (210, 0, .3, 'jubel', -23, 0, 'halle', dict(s=3.8, n=44)), (211, 'ende', .05, 'klatschen', -28, 0, 'halle', dict(s=1.6)),
    (212, 'ende', .5, 'papier', -33, .3, 'halle', dict(s=.7)), (212, 'ende', .95, 'husten', -33, .6, 'halle', {}), (214, V(.05), 0, 'stoff', -24, 0, 'nah', dict(s=.5)), (214, V(.1), 0, 'holzstoss', -24, .1, 'halle', {}), (214, V(.5), 0, 'papier', -29, 0, 'nah', dict(s=.5)),
    (216, 0, 0, 'lachen', -18, 0, 'halle', dict(s=2.4, n=40)), (216, V(.35), 0, 'schritte', -26, .1, 'halle', dict(s=1.9, rate=1.45, hart=.5)), (216, V(.6), 0, 'kauen', -30, 0, 'nah', dict(s=.9)), (217, 'ende', .05, 'kauen', -28, 0, 'nah', dict(s=.5)),
    (218, HAND_218, 0, 'polster', -27, 0, 'nah', dict(s=.3)), (218, V(.52), 0, 'husten', -30, -.6, 'halle', {}), (218, V(.80), 0, 'kauen', -29, 0, 'nah', dict(s=.5)),
    (219, FEHLER_219, -.45, 'summen', -27, 0, 'halle', dict(s=.5, hell=.9)), (219, FEHLER_219, 0, 'lampe_an', -18, 0, 'halle', {}), (219, FEHLER_219, .05, 'einsaugen', -19, 0, 'halle', dict(s=1.1)), (219, MELDUNG_219, 0, 'system', -14, 0, 'weite', dict(s=1.3, art=1)), (219, MELDUNG_219, .1, 'glas_riss', -25, 0, 'halle', {}), (219, V(.88), 0, 'system', -24, 0, 'halle', dict(art=3)), (220, 0, -.25, 'system', -22, 0, 'halle', {}),
    (221, 0, 0, 'lachen', -14, 0, 'halle', dict(s=3.2, n=48)), (221, .6, 0, 'lachen', -18, .3, 'halle', dict(s=2.4, n=30)), (222, 'ende', .0, 'lachen', -22, 0, 'halle', dict(s=1.6, n=30)),
    # =================================================== 3 Schulhof
    (301, 0, 0, 'schritte', -25, 0, 'aussen', dict(s=2.2, rate=1.5, hart=.6)), (303, 'ende', -.3, 'lachen', -29, .5, 'aussen', dict(s=1.1, n=3)), (304, V(.15), 0, 'schritte', -23, -.3, 'aussen', dict(s=1.2, rate=3.1)), (304, V(.65), 0, 'schritt', -19, 0, 'aussen', {}),
    (307, 'das', -.1, 'zuenden', -19, -.3, 'aussen', {}), (308, WURF_308, 0, 'wischer', -19, 0, 'aussen', dict(s=.4, von=-.7, nach=.2)), (308, 0, 0, 'feuerball', -14, -.2, 'aussen', dict(s=A(308, WEG_308))), (308, WEG_308, -.12, 'weg', -24, 0, 'nah', dict(s=.12)),
    (310, WURF_310, -.2, 'zuenden', -15, -.3, 'aussen', {}), (310, 0, 0, 'feuerball', -11, -.2, 'aussen', dict(s=A(310, WEG_310), gross=1.8)), (310, WEG_310, -.12, 'weg', -24, 0, 'nah', dict(s=.12)), (310, V(.70), 0, 'stoff', -27, .1, 'nah', dict(s=.35)), (310, V(.82), 0, 'ticken', -27, .1, 'nah', dict(s=.6, takt=.25)),
    (312, 0, -.05, 'stoff', -19, 0, 'nah', dict(s=.4)), (312, 0, .05, 'schritt', -21, 0, 'aussen', {}), (313, EIS_313, 0, 'eis', -16, 0, 'aussen', dict(s=2.1)), (314, 0, 0, 'eis', -28, -.3, 'aussen', dict(s=1.2)), (316, 'ende', .0, 'eis', -25, .1, 'aussen', dict(s=.7)), (317, V(.55), 0, 'eis', -20, -.2, 'aussen', dict(s=.5)), (317, V(.58), 0, 'knack', -16, -.2, 'aussen', {}), (317, V(.66), 0, 'schritte', -24, -.5, 'aussen', dict(s=1., rate=2.8)), (320, V(.60), 0, 'tuer', -24, .4, 'aussen', dict(s=1.3)),
    # =================================================== 4 Zimmer
    (401, V(.05), 0, 'tuer', -23, .5, 'zimmer', {}), (401, V(.38), 0, 'wischer', -29, .1, 'zimmer', dict(s=.3)), (401, V(.44), 0, 'holzstoss', -18, -.4, 'zimmer', {}), (401, V(.46), 0, 'eimer', -24, -.4, 'zimmer', dict(hoehe=2.2)), (401, V(.70), 0, 'polster', -19, 0, 'zimmer', {}), (401, V(.72), 0, 'knarren', -26, 0, 'zimmer', dict(s=.5)),
    (403, FENSTER_403, 0, 'system', -18, 0, 'zimmer', {}), *[(403, V(.25 + .13 * i), 0, 'zaehler', -31, .1, 'zimmer', dict(s=.25)) for i in range(4)], (405, 0, .1, 'atem', -36, 0, 'nah', dict(s=.5)),
    (406, BRUCH_406, 0, 'glasbruch', -12, 0, 'weite', dict(s=2.6)), (406, BRUCH_406, .05, 'tiefschlag', -13, 0, 'weite', dict(hoehe=.7)), (406, BRUCH_406, .5, 'einsaugen', -22, 0, 'weite', dict(s=1.1)), (406, V(.42), 0, 'klirren', -33, .3, 'zimmer', dict(s=1.4, n=9)), *[(406, UHR_406, .5 * i, 'klick', -21 - i, .5, 'nah', dict(f=.9 - .12 * i)) for i in range(3)],
    (407, FENSTER_407, 0, 'system', -13, 0, 'weite', dict(s=2.2, art=2)), *[(407, V(.20 + .14 * i), 0, 'system', -23 + i, 0, 'weite', dict(s=1.4, art=2)) for i in range(5)], (408, WARNUNG_408, 0, 'system', -14, 0, 'weite', dict(s=1.3, art=1)), (408, V(.40), 0, 'system', -18, 0, 'weite', dict(s=1.3, art=1)), (409, 'ende', .02, 'plopp', -26, .1, 'nah', dict(f=340)),
    (410, V(.05), 0, 'system', -20, 0, 'zimmer', dict(art=3)), (410, FALL_410, 0, 'holzstoss', -14, -.3, 'zimmer', dict(schwer=1.4)), (410, FALL_410, .05, 'polster', -17, .2, 'zimmer', {}), (410, FALL_410, .12, 'eimer', -24, .5, 'zimmer', dict(hoehe=1.7)), (410, FALL_410, .2, 'papier', -25, -.2, 'zimmer', dict(s=.7)), (410, FALL_410, .42, 'plopp', -25, .6, 'zimmer', dict(f=800)), (411, 0, -.15, 'stoff', -25, 0, 'zimmer', dict(s=.7)), (411, 'ende', .1, 'relais', -25, .4, 'zimmer', dict(an=0)),
    (412, 0, .2, 'knarren', -29, .1, 'zimmer', dict(s=1.5, tief_=.5)), *[(412, V(.25 + .17 * i), 0, 'herz', -21 + 2 * i, 0, 'nah', {}) for i in range(4)], (412, AUGE_412, -.5, 'einsaugen', -21, 0, 'weite', dict(s=.5)), (412, AUGE_412, 0, 'tiefschlag', -10, 0, 'weite', dict(hoehe=.7)), (412, AUGE_412, .1, 'monsteratem', -20, 0, 'mine', dict(s=1.5, f=27)), (413, 'ende', .0, 'tiefschlag', -13, 0, 'weite', dict(hoehe=.6)),
    # =================================================== 5 Dungeon
    (501, 0, 0, 'wischer', -26, 0, 'weite', dict(s=1.3, tief_=150, hoch_=900)), (501, V(.2), 0, 'portal', -24, 0, 'weite', dict(s=2.4)), (504, 'ende', .15, 'system', -24, .2, 'weite', dict(s=.7, art=1)), (504, 'ende', .1, 'portal', -24, .2, 'weite', dict(s=.8)), (505, 0, -.05, 'papier', -24, 0, 'nah', dict(s=.5, saat=3)), (508, 'ende', -.2, 'polster', -20, .2, 'aussen', {}), (508, 'ende', -.2, 'stoff', -24, .2, 'nah', dict(s=.4)), (509, 0, -.05, 'reissverschluss', -30, .1, 'nah', dict(s=.3)),
    *[(512, V(.12 + .19 * i), 0, 'durchgehen', -19 + .5 * i, -.3 + .2 * i, 'weite', {}) for i in range(4)], (513, 0, .1, 'kristall', -27, .4, 'mine', dict(s=2.5, f=1174.7)), (513, .3, 0, 'schritte', -27, 0, 'mine', dict(s=1.8, rate=3.6, hart=.6)),
    *[(514, V(x), 0, 'viech', -21, o, 'mine', dict(saat=i)) for i, (x, o) in enumerate(((.02, -.5), (.10, .5), (.20, -.2), (.33, .6), (.47, -.6), (.58, .2)))], *[(514, V(x), 0, n, -16, o, 'mine', k) for x, n, o, k in ((.07, 'feuer', -.3, dict(s=1.)), (.25, 'feuer', .2, dict(s=.9)), (.52, 'feuer', -.2, dict(s=1.1)), (.16, 'eisspeer', .4, dict(saat=1)), (.38, 'eisspeer', -.4, dict(saat=2)), (.43, 'eis', .3, dict(s=.9)))], (514, V(.62), 0, 'explosion', -20, 0, 'mine', dict(s=2.4, gross=.5)), (514, HANDY_514, .1, 'tippen', -26, .1, 'nah', dict(s=1.5)),
    (515, 'ende', -.1, 'zuenden', -24, -.2, 'mine', {}), (516, BEBEN_516, 0, 'tiefschlag', -13, 0, 'mine', {}), (516, BEBEN_516, 0, 'beben', -13, 0, 'mine', dict(s=3.6)), (516, PORTAL_WEG_516, -.5, 'einsaugen', -18, -.3, 'mine', dict(s=.5)), (516, PORTAL_WEG_516, 0, 'tiefschlag', -16, -.3, 'mine', dict(hoehe=1.3)), *[(516, ROT_516, i * .13, 'kristall', -21 - i, -.7 + .45 * i, 'mine', dict(s=1.6, f=622.3 / (1 + .06 * i), saat=i)) for i in range(4)], (516, ROT_516, .25, 'warnton', -20, 0, 'mine', dict(s=1.3)), (517, 0, -.2, 'system', -19, 0, 'mine', dict(s=1.2, art=1)),
    *[(518, V(x), 0, 'system', -18 + 1.2 * i, 0, 'mine', dict(s=1.1, art=1)) for i, x in enumerate(RAENGE_518)], *[(518, V(x), 0, 'buchstabe', -17 + 1.7 * i, 0, 'mine', dict(tief_=1.2 - .09 * i)) for i, x in enumerate(RAENGE_518)], (519, V(.05), 0, 'system', -15, 0, 'mine', dict(s=1.4, art=1)), (519, V(.45), 0, 'zaehler', -25, 0, 'mine', dict(s=.9)), (519, V(.80), 0, 'system', -15, 0, 'mine', dict(s=1.3, art=1)), (519, .3, 0, 'warnton', -27, 0, 'mine', dict(s=2.5)), (520, 'ende', .0, 'atem', -27, .3, 'nah', dict(s=.7)), (521, V(.45), 0, 'eis', -19, .3, 'mine', dict(s=1.1)), (521, 0, .1, 'herz', -20, 0, 'nah', {}), (521, 1., .0, 'herz', -18, 0, 'nah', {}), (522, 0, -.1, 'tippen', -28, .1, 'nah', dict(s=.4)),
    # =================================================== 6 Der vergessene König
    (601, 0, 0, 'steintuer', -12, 0, 'mine', dict(s=3.2)), (602, .2, 0, 'wischer', -24, 0, 'weite', dict(s=2., tief_=90, hoch_=600)), (602, V(.35), 0, 'zuenden', -20, -.6, 'mine', {}), (602, V(.45), 0, 'zuenden', -20, .6, 'mine', {}), (602, V(.55), 0, 'zuenden', -19, 0, 'mine', {}), (602, V(.25), 0, 'klirren', -32, 0, 'mine', dict(s=2., n=10)), (603, FENSTER_603, 0, 'system', -16, 0, 'mine', dict(s=1.3, art=1)), (603, V(.75), 0, 'tiefschlag', -14, 0, 'mine', dict(hoehe=.8)), (603, V(.75), .05, 'zuenden', -20, 0, 'mine', {}), (604, 'ende', .0, 'grollen', -26, 0, 'mine', dict(s=1.6)),
    (605, 0, .0, 'zuenden', -24, -.3, 'mine', {}), (606, 0, 0, 'anstieg', -16, 0, 'mine', dict(s=A(607, 0), ton=110)), (606, .2, 0, 'feuer', -18, 0, 'mine', dict(s=2.4)), (608, EXPL_608, 0, 'explosion', -8.5, 0, 'mine', dict(s=4.5, gross=1.3)), (608, EXPL_608, .15, 'druckwelle', -13, 0, 'mine', {}), (609, 0, -.1, 'atem', -26, -.2, 'nah', dict(s=.5, ein=1)), (610, 0, .1, 'wind', -32, 0, 'mine', dict(s=2., hoehe=300, heul=.1)), (610, V(.72), 0, 'stoff', -27, 0, 'mine', dict(s=.25)),
    (612, SCHNIPP_612, 0, 'schnippen', -12, 0, 'mine', {}), (612, SCHNIPP_612, .06, 'druckwelle', -15, -.2, 'mine', dict(s=1.4)), (612, WAND_612, 0, 'aufprall', -10, -.6, 'mine', {}), *[(614, SPEERE_614, .14 * i, 'eisspeer', -17, -.6 + .3 * i, 'mine', dict(saat=i)) for i in range(5)], (614, 0, .1, 'eis', -20, 0, 'mine', dict(s=1.)), *[(614, BRECHEN_614, .11 * i, 'splittern', -15 - i, .4 - .25 * i, 'mine', dict(s=1.5)) for i in range(4)], (614, BRECHEN_614, 0, 'tiefschlag', -17, 0, 'mine', {}),
    (615, V(.10), 0, 'weg', -18, 0, 'mine', dict(s=.3)), (615, V(.17), 0, 'tiefschlag', -15, 0, 'mine', dict(hoehe=.9)), (615, HIEB_615, 0, 'klinge', -25, .1, 'mine', dict(s=2., f=440., hart=.1)), *[(615, V(.48 + .15 * i), 0, 'herz', -20 + 2 * i, 0, 'nah', {}) for i in range(3)], (615, SAUS_615, -.15, 'saus', -12, 0, 'nah', dict(s=.5)),
    (616, SCHLAG_616, 0, 'fingerschlag', -7.5, 0, 'halle', dict(s=3.6)), (618, 0, -.1, 'stoff', -28, .1, 'nah', dict(s=.4)), (618, 'ende', .30, 'polster', -21, -.3, 'mine', {}),
    # =================================================== 7 Die wahre Kraft
    *[(701, V(x), 0, 'klinge', -27 + 1.5 * i, .1, 'mine', dict(s=1., f=392. + 20 * i, hart=.15, saat=3)) for i, x in enumerate((.10, .36, .62, .80))], *[(701, V(x), .05, 'knarren', -25, 0, 'mine', dict(s=.6, tief_=.6, saat=i)) for i, x in enumerate((.36, .62, .80))], (702, 0, .1, 'knarren', -30, 0, 'mine', dict(s=1.2, tief_=.5)),
    (704, BRUCH_704, 0, 'klinge', -12, 0, 'mine', dict(s=2.4, f=659.3, hart=1.6, saat=9)), (704, BRUCH_704, .02, 'glasbruch', -14, 0, 'mine', dict(s=2.6, gross=.8)), (704, BRUCH_704, .1, 'klirren', -18, 0, 'mine', dict(s=2., n=34)), (704, SPRUNG_704, -.3, 'wischer', -20, 0, 'mine', dict(s=.5, von=0, nach=.1)), (704, SPRUNG_704, .25, 'aufprall', -18, .1, 'mine', dict(s=1.4)), (706, 's1', -.4, 'stoff', -25, 0, 'nah', dict(s=.5)),
    (707, 0, 0, 'beben', -19, 0, 'mine', dict(s=3.)), (707, .1, 0, 'schwerter_heben', -13, 0, 'mine', dict(s=3.)), (708, 'ende', .0, 'tiefschlag', -12, 0, 'mine', {}), (709, STURM_709, 0, 'schwertsturm', -11, 0, 'mine', dict(s=A(710, 0, .1))), (710, 0, 0, 'schwertsturm', -20, 0, 'mine', dict(s=A(710, STEHT_710, .02))), (709, V(.55), 0, 'stoff', -27, 0, 'nah', dict(s=.3)),
    (711, TING_711, 0, 'ting', -21, .15, 'halle', dict(s=1.6)), (711, FALLEN_711, 0, 'klirren', -19, 0, 'mine', dict(s=1.6, n=30)), (713, 0, 0, 'beben', -18, 0, 'mine', dict(s=A(714, WEG_714))), (713, 'Dungeon', 0, 'aufladen', -14, 0, 'mine', dict(s=A(714, 0))), (714, 0, 0, 'strahl', -24, 0, 'mine', dict(s=A(714, WEG_714))), (715, NACH_715, 0, 'polster', -18, 0, 'mine', {}), (715, NACH_715, .05, 'eimer', -28, 0, 'mine', dict(hoehe=.8)),
    (716, 0, .0, 'schritt', -21, 0, 'mine', {}), (716, 's2', 0, 'tiefschlag', -22, 0, 'mine', dict(hoehe=.8)),
    (719, GLOCKE_719, 0, 'grosse_glocke', -6.5, 0, 'weite', dict(s=9.)), (719, RISSE_719, 0, 'risse', -16, 0, 'weite', dict(s=3.)), (719, KRONE_719, 0, 'glas_riss', -16, .1, 'mine', {}), (719, KRONE_719, .5, 'klinge', -18, .1, 'mine', dict(s=1.8, f=784., hart=1.2, saat=14)), (719, KRONE_719, .8, 'klirren', -22, .1, 'mine', dict(s=1.3, n=8)), (720, 0, -.25, 'system', -19, 0, 'mine', dict(s=1.3, art=1)),
    (723, GRIFF_723, 0, 'klinge', -18, .2, 'mine', dict(s=1.8, f=330., hart=1.2, saat=8)), (723, GRIFF_723, .28, 'klinge', -24, .2, 'mine', dict(s=1.2, f=345., hart=1., saat=8)), (723, KNIE_723, 0, 'aufprall', -19, 0, 'mine', dict(s=1.4)), (723, KNIE_723, .1, 'eimer', -28, 0, 'mine', dict(hoehe=.6)), (725, 'Schöpfer', 0, 'tiefschlag', -18, 0, 'weite', dict(hoehe=.7)),
    # =================================================== 8 Die verbotene Wahrheit
    (801, 0, .2, 'glitzern', -34, 0, 'weite', dict(s=3., dichte=5)), (802, 'zwölf', -.1, 'glitzern', -31, 0, 'weite', dict(s=2., dichte=9)), (802, 'Systems', 0, 'system', -28, .2, 'weite', {}),
    (806, KETTEN_806, -.1, 'tiefschlag', -12, 0, 'mine', {}), *[(806, KETTEN_806, .42 * i, 'ketten', -14, o, 'mine', dict(s=.9, saat=i)) for i, o in enumerate((-.6, .6, -.2, .3))], (806, V(.35), 0, 'warnton', -20, 0, 'mine', dict(s=A(807, 0))), (807, 0, -.15, 'system', -18, 0, 'mine', dict(s=1.3, art=1)), (807, 0, .2, 'warnton', -27, 0, 'mine', dict(s=A(807, 'ende'))), (808, 0, 0, 'ketten', -21, -.2, 'mine', dict(s=1.2, saat=5)), (808, 'ende', -.2, 'ketten', -18, .3, 'mine', dict(s=.7, saat=6)),
    (809, 'ende', -.1, 'einsaugen', -19, 0, 'mine', dict(s=.45)), (809, 'ende', .36, 'ketten', -13, 0, 'mine', dict(s=.9, saat=7)), (809, 'ende', .36, 'tiefschlag', -12, 0, 'mine', {}), (810, 'ende', .05, 'ketten', -13, .2, 'mine', dict(s=1., saat=8)), (811, FENSTER_811, 0, 'system', -11, 0, 'weite', dict(s=1.6, art=1)), (811, FENSTER_811, .0, 'tiefschlag', -13, 0, 'weite', dict(hoehe=.7)), (811, V(.45), 0, 'system', -16, 0, 'weite', dict(s=1.4, art=1)),
    (813, 's1' if 0 else 'ende', -.3, 'ketten', -26, 0, 'mine', dict(s=.8, saat=9)), (814, 'ende', .1, 'atem', -30, 0, 'mine', dict(s=1., ein=0)), (815, 0, .1, 'aufloesung', -18, 0, 'weite', dict(s=3.4)), (815, V(.10), 0, 'ketten', -25, -.3, 'mine', dict(s=.8, saat=10)), (815, SPLITTER_815, 0, 'splitter_faellt', -15, .1, 'mine', {}), (816, 'ende', .15, 'stoff', -28, 0, 'nah', dict(s=.4)),
    # =================================================== 9 Der zwölfte Thron
    (901, BLITZ_901, -.1, 'blitz_weiss', -13, 0, 'weite', {}), (901, V(.45), 0, 'schritte', -23, -.4, 'aussen', dict(s=1.5, rate=5.5)), (901, V(.5), 0, 'schritte', -24, .5, 'aussen', dict(s=1.3, rate=5.)), (904, 'ende', -.5, 'jubel', -16, 0, 'aussen', dict(s=2.4, n=34)),
    (907, SPLITTER_907, 0, 'stoff', -24, 0, 'nah', dict(s=.5)), (907, V(.30), 0, 'kristall', -24, 0, 'nah', dict(s=1.6, f=2637.)), (907, V(BLITZ_907), -.5, 'einsaugen', -20, 0, 'weite', dict(s=.5)), (907, V(BLITZ_907), 0, 'tiefschlag', -14, 0, 'weite', {}), (907, V(BLITZ_907), .12, 'klinge', -18, .2, 'weite', dict(s=1.8, f=392., hart=.4, saat=3)), (907, V(BLITZ_907), .8, 'grosse_glocke', -24, 0, 'weite', dict(s=4.)),
    (909, 0, 0, 'wischer', -18, 0, 'weite', dict(s=2.2, tief_=120, hoch_=900)), *[(909, V(.38 + .15 * i), 0, 'tiefschlag', -21 + i, (-.5, .5, 0)[i], 'weite', dict(hoehe=.7)) for i in range(3)], (914, 'ende', .0, 'donner', -24, 0, 'weite', dict(s=3.5, nah=.2)),
    (915, 0, 0, 'wischer', -22, 0, 'weite', dict(s=2.4, tief_=100, hoch_=700)), (915, V(.35), 0, 'ketten', -25, 0, 'weite', dict(s=1.4, saat=12)), *[(915, V(x), 0, 'herz', -21 + 2 * i, 0, 'weite', {}) for i, x in enumerate((.45, .57, .69, .80, .90))], (915, RISS_915, 0, 'klinge', -18, 0, 'weite', dict(s=1.8, f=277.2, hart=1.4, saat=21)), (915, RISS_915, .05, 'glas_riss', -18, 0, 'weite', {}), (916, KETTE_916, 0, 'kette_bricht', -7.5, 0, 'weite', {}), (917, 0, -.2, 'system', -20, 0, 'weite', dict(s=1.4, art=2)), (917, 0, -.2, 'system', -23, 0, 'weite', {}),
]
