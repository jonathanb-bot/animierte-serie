"""Figurenblatt und Kulissenprobe (Nummern 1–40, nicht im Film). Bilder: hilfe/bogen.sh <ziel> 640 8 3 1 2 3"""
from szenen.werkzeug import *


def studio(farbe=(.10, .12, .17)):
    W.DUNST.update(dichte=0); W.himmel('hoehle', 3); kasten('StB', (80, 60, .4), 0, ort=(0, 10, -.2), mats=[mat('StudioB', farbe, rau=.5)]); kasten('StW', (80, .4, 50), 0, ort=(0, 18, 20), mats=[mat('StudioB', farbe, rau=.5)])


@szene(1)
def p1(z):
    studio(); F = [kael(), leon(), mira(), finn(), lehrer()]; X = (-7.2, -3.6, 0, 3.6, 7.2)
    for f, x, p in zip(F, X, ('taschen', 'stolz', 'verschraenkt', 'locker', 'locker')): grund(f, ort=(x, 0, 0), drehung=0, **P[p])
    licht3((0, 0, 3.5), 1.7, 0, abstand=14, gr=3.5)
    def pose(t):
        for f in F: lebe(f, t)
    z.cam(0, (0, -22, 4.2), (0, 0, 2.9), linse=42); z.cam(.5, (0, 20 - 4, 5), (0, 0, 3.0), linse=24); return pose


@szene(2)
def p2(z):
    studio(); F = [kael(), leon(), mira(), finn(), lehrer(), kael(True)]
    for i, f in enumerate(F): grund(f, ort=(i * 7, 0, 0), drehung=0, **P['locker']); licht3((i * 7, 0, 4.5), .55, 0, abstand=7)
    def pose(t):
        for f in F: lebe(f, t)
    for i, f in enumerate(F):
        h = 4.7 * f.wurzel.scale[2]
        for j, w in enumerate((.25, 1.35, 2.7)): z.cam((i * 3 + j) * .05, (i * 7 + S(w) * 4.6, -C(w) * 4.6, h + .3), (i * 7, 0, h - .15), linse=46)
    return pose


@szene(3)
def p3(z):
    studio((.12, .05, .05)); m = Malzar(); grund(m, ort=(0, 0, 0), drehung=0, **P['locker']); k = Koenigsschwert(eltern=None); halte(m, 'R', k.wurzel, ort=(0, -.02, -1.04), dreh=(0, 0, 0)); v = kael(); grund(v, ort=(-8, -2, 0), **P['taschen']); licht3((0, 0, 9), 7, 0, abstand=20, gr=5)
    def pose(t): lebe(m, t, armR=(-.5, .3, .3), ellR=.9); m.mimik(1, .3); lebe(v, t)
    z.cam(0, (4, -30, 6), (-1, 0, 7), linse=38); z.cam(.5, (4, -11, 13.5), (0, 0, 12), linse=46); z.cam(1, (-10, 15, 9), (0, 0, 7), linse=26); return pose


@szene(4)
def p4(z):
    studio((.12, .05, .05)); m = Monster(); v = kael(); grund(v, ort=(-6.5, -3, 0), **P['taschen']); licht3((0, 0, 7), 5, 0, abstand=18, gr=5); M = [Kleinmonster(i) for i in range(4)]
    def pose(t): m.pose(t, maul=.5); lebe(v, t); [k.pose(t, ort=(6 + 2.8 * (i % 2), -5 + 3 * (i // 2), 0), drehung=-.3) for i, k in enumerate(M)]; M[3].eis(True)
    z.cam(0, (0, -30, 6), (0, 0, 5.5), linse=40); z.cam(.5, (3.5, -14, 9), (0, 0, 8.7), linse=42); z.cam(1, (9, -16, 3), (7.5, -3.5, 1.5), linse=40); return pose


@szene(5)
def p5(z):
    studio(); G = [Gott(i) for i in range(6)]
    for i, g in enumerate(G): grund(g, ort=(-10 + 4 * i, 0, 0), drehung=0, **P['locker'])
    licht3((0, 0, 3.5), 2, 0, abstand=14, gr=3.5); c = chipstuete(None, (12.3, -4, 3), 1.6); handy(None, (14.2, -4, 3), gr=1.6, bild='kein_netz'); sandwich(None, (16, -4, 3), 1.6); splitter_krone(None, (17.5, -4, 3), 2.5); rucksack(None, (20, -3, 3))
    def pose(t): [lebe(g, t) for g in G]
    z.cam(0, (0, -22, 4.2), (0, 0, 3.4), linse=36); z.cam(.5, (16, -18, 3.6), (16, -4, 3), linse=50); licht3((16, -4, 3), 1, 0, abstand=9); return pose


@szene(6)
def p6(z):
    studio((.03, .035, .05)); a = Fenster(paare(STATUS_FALSCH), 'blau', 4.8, kopf='STATUS', splitter=True); b = Fenster(paare(STATUS_WAHR), 'schwarz', 6.2, kopf='WAHRE STATUSWERTE'); c = Fenster([('SYSTEMFEHLER', .5, 'titel'), ('UNBEKANNTE EXISTENZ ERKANNT', .26, 'm'), ('MESSUNG NICHT MÖGLICH', .26, 'm'), ('ZUGRIFF VERWEIGERT', .34, 'm')], 'rot', 5.6); d = Fenster(paare(STATUS_FALSCH), 'blau', 4.8, kopf='STATUS', splitter=True)
    for f, x in ((a, -9), (b, -2.6), (c, 4.0), (d, 10.5)): f.wurzel.location = (x, 0, 4)
    r = Risse((0, 6, 8), 9)
    def pose(t): a.pose(t, -9); b.pose(t, -9); c.pose(t, -9); d.pose(t, -9, bruch=t - .5); r.pose(.7)
    z.cam(0, (0, -24, 4.5), (0.5, 0, 4.4), linse=40); return pose


def leer_(t): pass


@szene(11)
def p11(z):
    w = W.stadt(); m = Monster(4.5); k = kael(); grund(k, ort=w['sitz'] + Vector((0, 0, -.55)), drehung=.1, **P['sitzt'])
    def pose(t): m.pose(t, maul=.3, ort=(0, 0, 0), drehung=0.); w['glut'].pose(t); w['flackern'](t); w['rauch'].pose((0, -90, 20)); lebe(k, t)
    z.cam(0, (-9, -95, 5), (0, 0, 27), linse=24); z.cam(.5, (9.5, 76, 6.5), (2, 20, 14), linse=24); return pose


@szene(12)
def p12(z):
    a = W.arena(); l = leon(); grund(l, ort=a['buehne'], drehung=pi, **P['locker']); t_ = lehrer(); grund(t_, ort=a['lehrer'], drehung=-pi / 2 + .5, **P['locker'])
    def pose(t): a['kristall'].pose(t); a['publikum'].pose(t); lebe(l, t); lebe(t_, t); greif(l, 'R', (-.4, .6, 5.6))
    z.cam(0, (-20, -46, 20), (0, 4, 7), linse=24); z.cam(.5, (4.5, -12, 4.2), (0, 0, 5.6), linse=30); return pose


@szene(13)
def p13(z):
    s = W.schulhof(); k = kael(); grund(k, ort=(0, -6, 0), drehung=pi, **P['taschen'])
    def pose(t): s['gruppen'].pose(t); s['blueten'].pose(t); lebe(k, t)
    z.cam(0, (3, -24, 6), (0, 20, 8.5), linse=26); z.cam(.5, (-2.4, 3, 4.6), (0, -8, 4), linse=30); return pose


@szene(14)
def p14(z):
    r = W.zimmer(); k = kael(); grund(k, ort=r['stuhl_ort'], drehung=pi - .5, **P['sitzt'])
    def pose(t): r['schweben'](t, weich(t, .9, 1.)); lebe(k, t)
    z.cam(0, (1.5, -11, 5.4), (-.3, 3, 3.6), linse=24); z.cam(.5, (-7.5, -2, 5.4), (4, 5, 2.6), linse=24); z.cam(1, (2.0, -7, 4.4), (-3, 5, 4), linse=26); return pose


@szene(15)
def p15(z):
    p = W.portalplatz(); pu = Publikum([(-9 + 2.6 * i + .6 * (j % 2), -8 - 2.8 * j, 0, pi) for i in range(8) for j in range(4)], ('steht', 'arme', 'tuschelt'), 9, 3)
    def pose(t): p['portal'].pose(t); pu.pose(t)
    z.cam(0, (-8, -27, 8), (0, 6, 6), linse=26); return pose


@szene(16)
def p16(z):
    h = W.hoehle(); k = kael(True); grund(k, ort=(0, -6, 0), drehung=pi, **P['handy'])
    def pose(t): h['portal'].pose(t); h['rot'](1. if t > .5 and t < 1 else 0.); h['tuer'](.5); lebe(k, t)
    z.cam(0, (3, 14, 4), (0, -20, 6), linse=24); z.cam(.5, (3, 14, 4), (0, -20, 6), linse=24); z.cam(1, (0, 20, 5), (0, 74, 15), linse=22); return pose


@szene(17)
def p17(z):
    s = W.thronsaal(); m = Malzar(); grund(m, ort=s['thron_sitz'], drehung=0, **P['sitzt']); k = kael(True); grund(k, ort=s['kinder'], drehung=pi, **P['taschen'])
    def pose(t): lebe(m, t); s['flackern'](t); lebe(k, t); s['schwerter'].pose(t, 0 if t < 1 else 1, 0 if t < 1.5 else 1, s['kinder'] + Vector((0, 0, 4.5)))
    z.cam(0, (4, -62, 5), (0, 0, 12), linse=24); z.cam(.5, (6, -18, 9), (0, 2, 12), linse=28); z.cam(1, (8, -60, 7), (0, -20, 13), linse=22); z.cam(1.5, (3.2, -51, 5.6), (0, -40, 4.6), linse=26); return pose


@szene(18)
def p18(z):
    h = W.himmelsraum()
    def pose(t): h['riss'].pose(.8); h['inschrift_hell'](2.); [lebe(g, t, unruhe=.2) for g, o, d in h['goetter']]
    z.cam(0, (0, -95, 60), (0, 5, 4), linse=24); z.cam(.5, (4, -8, 6), (0, 40, 16), linse=26); z.cam(1, (0, 10, 15), (20, -40, 16), linse=26); return pose
