"""Alle Geräusche des Films, komplett errechnet (keine Aufnahmen). Jede Funktion gibt Mono (n,) oder Stereo (2, n) zurück.
python ton/geraeusche.py            rechnet jedes Geräusch einmal und zeigt Länge, Stärke und Spitze
python ton/geraeusche.py tuer 3     schreibt ein Geräusch als ton/pruefung/tuer.wav"""
import numpy as np
from klang import *
FORMANTEN = {'a': ((760, 130, 1), (1220, 150, .6), (2600, 260, .25)), 'o': ((430, 90, 1), (820, 110, .55), (2500, 260, .12)), 'e': ((440, 90, 1), (1850, 180, .42), (2550, 260, .25)), 'u': ((330, 80, 1), (750, 110, .35), (2300, 260, .06)), 'i': ((300, 80, 1), (2150, 200, .35), (2950, 260, .25))}


# ------------------------------------------------------------ Bausteine
def saege(f):
    """Sägezahn mit wandernder Tonhöhe, Kanten geglättet."""
    p = np.cumsum(f) / SR; return tief((2 * (p % 1) - 1).astype(np.float32), 9000, 1)


def mund(x, v):
    return sum(g * reso(x, f, b) for f, b, g in FORMANTEN[v])


def koerner(s, rate, kern, *k, huell=None, streu=(.3, 1.)):
    """Viele gleiche kleine Ereignisse zufällig verteilt (Tropfen, Knistern, Klatschen), Stereo."""
    r = zufall('k', *k); n = n_(s); m = r.poisson(rate * s); out = np.zeros((2, n), np.float32); i = r.integers(0, n, m); a = r.uniform(*streu, m) ** 2; w = r.uniform(0, np.pi / 2, m)
    if huell is not None: a = a * huell[i] * (r.random(m) < np.maximum(.05, huell[i]))
    np.add.at(out[0], i, a * np.cos(w)); np.add.at(out[1], i, a * np.sin(w))
    return sg.oaconvolve(out, np.atleast_2d(kern).astype(np.float32), axes=1)[:, :n].astype(np.float32)


def folge(s, zeiten, fn):
    """Einzelne Ereignisse fn(i) an festen Sekunden übereinanderlegen."""
    n = n_(s); out = None
    for i, t in enumerate(zeiten):
        x = fn(i); a = n_(t) if t > 0 else 0
        if out is None: out = np.zeros(x.shape[:-1] + (n,), np.float32)
        e = min(n, a + x.shape[-1])
        if e > a: out[..., a:e] += x[..., :e - a]
    return out if out is not None else np.zeros(n, np.float32)


def stoss(f0, f1, s, abfall, schaerfe=.03):
    """Tonfahrt nach unten, Grundlage für Schläge und Tritte."""
    t = zeit(s); f = f1 + (f0 - f1) * np.exp(-t / schaerfe); return (np.sin(TAU * np.cumsum(f) / SR) * np.exp(-t / abfall) * np.minimum(1, t / .002)).astype(np.float32)


# ------------------------------------------------------------ Schläge, Wischer, Anstiege
def tiefschlag(s=2.2, hoehe=1.):
    t = zeit(s); x = stoss(150 * hoehe, 41 * hoehe, s, .55, .05) + .35 * stoss(260 * hoehe, 82 * hoehe, s, .18, .03); x += tief(rausch(s, 'ts'), 320) * np.exp(-t / .09) * .9; x += band(rausch(s, 'ts2'), 900, 3800) * np.exp(-t / .02) * .18; return sanft(np.tanh(1.5 * x), .001, .4)


def grollen(s=4., dunkel=110):
    x = tief(rausch(s, 'gr', dunkel), dunkel, 3) * (.5 + wandern(s, 3, 'gr')); return sanft(hoch(x, 24), .3 * s, .4 * s)


def wischer(s=.42, hoch_=2600, tief_=350, mitte=.55, breit=.55, von=-.8, nach=.8):
    """Kamera- oder Bewegungswischer, läuft im Stereobild von links nach rechts."""
    t0 = s * mitte; f = lambda t: tief_ + (hoch_ - tief_) * np.exp(-((t - t0) / (s * .24)) ** 2); x = formen(rausch(s + .1, 'wi', s, hoch_), glocke(f, breit))[:n_(s)]; t = zeit(s); h = np.where(t < t0, (t / t0) ** 2.2, np.maximum(0, 1 - (t - t0) / (s - t0)) ** 1.7)
    w = (np.interp(t, [0, s], [von, nach]) + 1) * np.pi / 4; return sanft(np.stack([x * h * np.cos(w), x * h * np.sin(w)]), .01, .03)


def anstieg(s=3., von=180, nach=5200, ton=0):
    """Spannungsanstieg, endet hart auf dem Ziel."""
    t = zeit(s); q = t / s; x = np.stack([formen(rausch(s, 'an', s, k), glocke(lambda u: von * (nach / von) ** (np.clip(u / s, 0, 1) ** 1.4), .6)) for k in (0, 1)]) * 1.6
    if ton:
        for k, (d, c) in enumerate(((1, 0), (1.006, 1), (1.5, 0), (2.003, 1))): x[c] += .12 * tief(saege(ton * d * 2 ** (q ** 1.5)), 2600)
    return sanft(x * q ** 2.4, .05, .012)


def einsaugen(s=1.4):
    """Der Ton wird aus dem Raum gesogen: rückwärts laufender Nachhall, immer dumpfer, dann nichts."""
    t = zeit(s); q = t / s; x = np.stack([formen(rausch(s, 'es', k), glocke(lambda u: 3200 * (110 / 3200) ** np.clip(u / s, 0, 1), .8)) for k in (0, 1)]); x = x * np.exp((q - 1) * 4.6); x += .5 * np.sin(TAU * np.cumsum(190 * (34 / 190) ** q) / SR) * q ** 3; return sanft(x, .05, .008)


def luftstoss(s=1.1): return sanft(np.stack([tief(formen(rausch(s, 'ls', k), glocke(lambda t: 160 + 900 * np.exp(-t / .16), .8)), 2600) for k in (0, 1)]) * np.minimum(1, zeit(s) / .02) * np.exp(-zeit(s) / .28), .003, .2)


def glitzern(s=2.5, dichte=9, hell=1., abfall=.5, mehr=0):
    """Sternenglitzern: feine hohe Töne aus der D-Dur-Fünftonleiter. mehr=1: wird zum Ende dichter."""
    r = zufall('gl', s, dichte); q = [0, 2, 4, 7, 9]; m = max(3, int(s * dichte)); z = np.sort(r.random(m) ** (.5 if mehr else 1)) * s * .88
    def ping(i):
        f = 293.66 * 4 * hell * 2 ** (r.integers(0, 3) + q[r.integers(5)] / 12); return stereo(moden(1.6, ((f, abfall, 1), (f * 2.01, abfall * .4, .22), (f * 3.9, .05, .10)), .004) * r.uniform(.2, 1) ** 1.5, r.uniform(-.9, .9))
    return sanft(folge(s + 1.2, z, ping), .005, .4)


def herz(s=1.1, tempo=0.): return folge(s, (0, .24), lambda i: tief(stoss(95 - 15 * i, 46, .4, .085, .02), 180) * (1 - .3 * i))


def ticken(s=4., takt=.5): return folge(s, np.arange(.02, s - .03, takt), lambda i: moden(.09, ((2350 if i % 2 else 1850, .010, 1), (4100, .005, .5), (640, .016, .5)), .0005))


# ------------------------------------------------------------ Orte
def regen(s=10., dicht=1.):
    """Regen: weicher Grund, darüber einzelne Tropfen auf Stein."""
    x = np.stack([band(rausch(s, 'rg', k), 500, 7500, 1) for k in (0, 1)]) * .30 * (.85 + .3 * wandern(s, .7, 'rg')); t = zeit(.05); tr = [np.exp(-t / .006) * np.sin(TAU * f * t * (1 + 3 * t)) for f in (1500, 2700, 4300)]
    for i, y in enumerate(tr): x += koerner(s, 120 * dicht, y * np.exp(-t / .004), 'tr', i) * .24
    return sanft(tief(x, 8500, 1), .4, .6)


def scheibenregen(s=6.): return sanft(tief(regen(s, .5), 1700) + koerner(s, 22, np.exp(-zeit(.06) / .008) * np.sin(TAU * 950 * zeit(.06)), 'sr') * .5, .3, .5)


def donner(s=5., nah=.5):
    r = zufall('do', s, nah); t = zeit(s); h = sum(a * np.exp(-np.maximum(0, t - b) / c) * (t > b) * np.minimum(1, np.maximum(0, t - b) / .03) for a, b, c in [(1, .02, .5)] + [(r.uniform(.3, .8), r.uniform(.2, s * .55), r.uniform(.3, .9)) for _ in range(6)]); x = np.stack([tief(rausch(s, 'do', k), 130 + 130 * nah, 2) for k in (0, 1)]) * h * 3
    x += np.stack([band(rausch(s, 'dk', k), 300, 2600) for k in (0, 1)]) * np.exp(-t / .07) * nah * .8; return sanft(np.tanh(hoch(x, 28)), .004, s * .4)


def wind(s=10., hoehe=420, heul=.5):
    """Wind mit leisem Heulen, beide Seiten wandern getrennt."""
    o = []
    for k in (0, 1):
        m = wandern(s + 1, .35, 'wm', k, s); f = lambda t: hoehe * 2 ** (1.3 * (np.interp(t, np.arange(len(m))[::480] / SR, m[::480]) - .4)); x = formen(rausch(s, 'wd', k), glocke(f, .75)) + heul * 1.3 * formen(rausch(s, 'wh', k), glocke(lambda t: 1.7 * f(t), .07)); o.append(x * (.35 + .8 * m[:n_(s)]))
    return sanft(np.stack(o), .8, .9)


def meer(s=12., wellen=7.5):
    """Brandung: jede Welle rollt an, bricht und zieht sich zischend zurück."""
    r = zufall('me', s); t = zeit(s); x = np.stack([tief(rausch(s, 'mg', k), 420) for k in (0, 1)]) * .5; b = -r.uniform(1, wellen)
    while b < s:
        u = (t - b) / (wellen * r.uniform(.85, 1.15)); h = np.where((u > 0) & (u < 1), np.sin(np.pi * np.clip(u, 0, 1) ** .6) ** 2, 0); g = np.where((u > .25) & (u < 1.5), np.maximum(0, 1 - (u - .25) / 1.25) ** 2 * np.clip((u - .25) * 3.5, 0, 1), 0); q = r.uniform(.3, .7)
        x += np.stack([band(rausch(s, 'mw', k, b), 120, 900) * h * 1.1 + band(rausch(s, 'mz', k, b), 1200, 6000, 1) * g * .28 for k in (0, 1)]) * np.array([[q], [1 - q]]) * 1.5; b += wellen * r.uniform(.75, 1.1)
    return sanft(x, .8, 1.)


def moewe(s=1.9, hoehe=1.):
    def ruf(i):
        d = .30 + .05 * (i % 3); t = zeit(d); q = t / d; f = hoehe * (880 + 620 * np.sin(np.pi * np.minimum(1, q * 1.5) * .62) - 420 * q ** 2); x = saege(f) * (1 + .3 * np.sin(TAU * 38 * t)); return sanft(reso(x, 1500 * hoehe, 700) + .7 * reso(x, 2900 * hoehe, 900), .03, .12) * (1 - .12 * i)
    return folge(s, (0, .42, .80, 1.15), ruf)


def kraehe(s=1.5, hoehe=1., rufe=3):
    def ruf(i):
        d = .30; t = zeit(d); f = hoehe * (330 + 110 * np.sin(np.pi * t / d)) * (1 + .05 * wandern(d, 60, 'kr', i)); x = saege(f) * (.45 + .55 * (np.sin(TAU * 74 * t) > -.2)) + .35 * rausch(d, 'kr', i); return sanft(reso(x, 1150 * hoehe, 320) + .8 * reso(x, 1900 * hoehe, 420) + .3 * reso(x, 3300, 700), .015, .09)
    return folge(s, np.arange(rufe) * .44, ruf)


def fluegel(s=1.2, rate=8): return sanft(folge(s, np.arange(0, s - .1, 1 / rate), lambda i: band(rausch(.13, 'fl', i), 250, 1900) * np.sin(np.pi * zeit(.13) / .13) ** 2), .02, .2)


def summen(s=6., f=50, hell=.25):
    """Lampenbrummen mit hauchfeinem Sirren."""
    t = zeit(s); r = 1 + .06 * wandern(s, 2, 'su'); x = sum(a * np.sin(TAU * f * k * t + k) for k, a in ((1, .5), (2, 1), (3, .28), (4, .42), (6, .16), (8, .10), (12, .05))); return sanft(np.stack([x * r + hell * .2 * np.sin(TAU * 3120 * t) * wandern(s, 5, 'sh'), x * r + hell * .2 * np.sin(TAU * 3127 * t) * wandern(s, 5, 'si')]), .25, .35)


def raumton(s=8., f=260): return sanft(np.stack([tief(rausch(s, 'rt', k, f), f, 1) for k in (0, 1)]) * (.9 + .2 * wandern(s, .5, 'rt')), .5, .7)


def projektor(s=8., rate=18):
    """Filmprojektor: Rattern der Greifer, Motor, Lüfter."""
    k = moden(.05, ((780, .006, 1), (1900, .004, .7), (3300, .003, .4), (240, .012, .6)), .0004); r = zufall('pr', s); z = np.zeros(n_(s), np.float32); i = np.minimum(len(z) - 1, ((np.arange(0, s, 1 / rate) + r.normal(0, .0012, len(np.arange(0, s, 1 / rate)))) * SR).clip(0).astype(int)); z[i] = r.uniform(.7, 1, len(i)); x = sg.oaconvolve(z, k)[:len(z)]; x += .05 * summen(s, 48, 0)[0] + .03 * band(rausch(s, 'pl'), 200, 1400); return sanft(x, .3, .4)


# ------------------------------------------------------------ Schritte, Dinge
def schritt(s=.35, hart=1., saat=0):
    x = .8 * stoss(150, 62, s, .035, .012) + hart * .5 * moden(s, ((410, .012, 1), (980, .008, .6), (2300, .004, .4)), .0008); x += band(rausch(s, 'st', saat), 700, 4200) * np.exp(-zeit(s) / .018) * .16 * hart; return sanft(x, .001, .05)
def schritte(s=3., rate=2., hart=1., nass=0.):
    def f(i):
        x = schritt(.35, hart, i) * (.8 + .2 * (i % 2))
        if nass: x = x + nass * .25 * band(rausch(.35, 'ns', i), 1200, 6500) * np.exp(-((zeit(.35) - .05) / .035) ** 2)
        return stereo(x, .12 * (-1) ** i)
    r = zufall('sc', s, rate); z = np.arange(0, s - .1, 1 / rate); return folge(s + .2, z + r.uniform(0, .02, len(z)), f)
def pfoten(s=3., rate=7., schwer=1.):
    """Galopp: Viererschläge, weich und schwer."""
    z = [b + d for b in np.arange(0, s - .1, 4 / rate) for d in np.array((0, .15, .42, .55)) * 4 / rate]; return sanft(folge(s + .2, z, lambda i: stereo(stoss(120, 48, .3, .06 * schwer, .02) + .18 * band(rausch(.3, 'pf', i), 400, 2200) * np.exp(-zeit(.3) / .02) + .10 * moden(.3, ((2600, .006, 1), (3900, .004, .7)), .0005), .2 * (-1) ** i)), .002, .1)


def tapsen(s=1.4, rate=11): return sanft(folge(s, np.arange(0, s - .05, 1 / rate), lambda i: moden(.05, ((1900 + 300 * (i % 3), .006, 1), (3700, .004, .5)), .0006) * (.7 + .3 * (i % 2))), .002, .05)
def klick(s=.25, f=1.): return moden(s, ((1450 * f, .008, 1), (2900 * f, .005, .7), (520 * f, .014, .7), (4700 * f, .003, .3)), .0004)
def riegel(s=.5): return folge(s, (0, .07), lambda i: moden(.4, ((1180, .05, .6), (2470, .035, .5), (3920, .02, .35), (430, .02, .8)), .0005) * (1 - .35 * i))
def tuerchen(s=.7, auf=1):
    """Türchen der Laterne: kurzes Quietschen und Klack."""
    t = zeit(.32); q = t / .32; f = (900 + 500 * q) if auf else (1400 - 500 * q); return folge(s, (0, .30) if not auf else (.10, 0), lambda i: sanft(.10 * np.sin(TAU * np.cumsum(f) / SR) * (1 + .6 * np.sin(TAU * 41 * t)), .03, .08) if i == 0 else riegel(.38))
def knarren(s=1.2, tief_=1., saat=0):
    """Tür oder Holz: ruckelnde Reibung durch feste Resonanzen."""
    t = zeit(s); r = 18 + 70 * np.sin(np.pi * t / s) * (.5 + .5 * wandern(s, 5, 'kn', saat)); p = np.cumsum(r) / SR; x = np.zeros(len(t), np.float32); x[1:][np.floor(p[1:]) > np.floor(p[:-1])] = 1; y = sum(a * reso(x, f * tief_, f * .05) for f, a in ((430, 1), (870, .9), (1510, .7), (2350, .35))); y = y * np.sin(np.pi * t / s) ** .5; return sanft(y / np.abs(y).max() * .5, .03, .15)
def tuer(s=1.6): return folge(s, (0, .95), lambda i: knarren(1.0) * .8 if i == 0 else stoss(140, 58, .6, .09) * 1.1 + moden(.6, ((310, .03, .5), (720, .02, .3)))) * 1.
def hebel(s=1.6):
    def f(i): return moden(.9, ((92, .10, 1.2), (233, .07, .8), (515, .09, .6), (1130, .07, .4), (2050, .05, .25), (3300, .03, .12)), .001) * (1, .4, .55)[i]
    return sanft(folge(s, (0, .11, .19), f) + .5 * np.pad(knarren(.3, 1.6), (0, n_(s) - n_(.3))), .002, .2)
def zahnraeder(s=3., rate=9., ab=0.):
    """Ratsche und Räder. ab: wird bis zum Ende um so viele Schritte pro Sekunde schneller."""
    z = [0.]
    while z[-1] < s: z.append(z[-1] + 1 / (rate + ab * z[-1] / s))
    return sanft(folge(s, z[:-1], lambda i: moden(.16, ((640 + 60 * (i % 4), .018, 1), (1390, .014, .7), (2750, .009, .4), (180, .03, .7)), .0006) * (.75 + .25 * (i % 2))) + .12 * tief(summen(s, 38, 0)[0], 300), .05, .15)
def stromstoss(s=.9): return sanft((band(rausch(s, 'ss'), 1200, 9000) * (wandern(s, 70, 'ss') > .55) * .7 + .35 * np.sign(np.sin(TAU * 100 * zeit(s))) * wandern(s, 30, 'sb')) * np.exp(-zeit(s) / .25), .002, .15)
def eimer(s=.9, hoehe=1.): return moden(s, tuple((f * hoehe, d, a) for f, d, a in ((390, .16, 1), (652, .22, .8), (1015, .17, .7), (1490, .12, .5), (2210, .09, .35), (3170, .05, .2))), .0008) + .4 * stoss(160, 90, s, .04)
def besen(s=.8): return sanft(folge(s, (0, .36), lambda i: band(rausch(.30, 'be', i), 1800, 7500) * np.sin(np.pi * zeit(.30) / .30) ** 1.5), .01, .05)
def papier(s=.7, saat=0): return sanft(hoch(rausch(s, 'pa', saat), 1700) * (wandern(s, 45, 'pa', saat) ** 4) * np.sin(np.pi * zeit(s) / s) ** .6, .01, .1)
def stempel(s=.4): return stoss(170, 70, s, .05) + .25 * moden(s, ((520, .02, 1), (1240, .012, .6)))
def kreide(s=.6): return sanft(band(rausch(s, 'kd'), 2200, 6200) * (wandern(s, 16, 'kd') > .42) * wandern(s, 30, 'ke'), .01, .05)
def holzstoss(s=.5, schwer=1.): return stoss(190, 74 / schwer, s, .07 * schwer) + .5 * moden(s, ((310, .03, 1), (560, .025, .7), (1180, .012, .4)))
def polster(s=.5): return tief(stoss(130, 55, s, .08) + .5 * tief(rausch(s, 'po'), 700) * np.exp(-zeit(s) / .05), 900)
def plumps(s=1.4): return sanft(stoss(110, 36, s, .22, .05) + .6 * tief(rausch(s, 'pp'), 420) * np.exp(-zeit(s) / .12), .002, .3)
def stoff(s=.5, saat=0): return sanft(band(rausch(s, 'sf', saat), 500, 3800, 1) * np.sin(np.pi * zeit(s) / s) ** 2 * (.5 + wandern(s, 18, 'sf', saat)), .02, .08)
def buersten(s=2., rate=5.): return sanft(folge(s, np.arange(0, s - .1, 1 / rate), lambda i: band(rausch(.15, 'bu', i), 2600 + 500 * (i % 2), 7800) * np.sin(np.pi * zeit(.15) / .15) ** 2), .02, .05)
def motor(s=4.): t = zeit(s); return sanft(tief(saege(31 + 3 * wandern(s, 1, 'mo')) * (1 + .5 * np.sin(TAU * 15.5 * t)) + .4 * rausch(s, 'mo'), 210) + .05 * np.sin(TAU * 88 * t), .5, 1.2)
def hupe(s=.6): return sanft(tief(saege(np.full(n_(s), 311.)) + saege(np.full(n_(s), 392.)), 2300), .015, .08)
def glocke7(s=5., f=196.): return sanft(moden(s, tuple((f * m, d, a) for m, d, a in ((.5, 3.2, .5), (1, 2.4, .9), (1.19, 1.8, .6), (1.5, 1.3, .35), (2, 1.5, .7), (2.74, .7, .3), (3.76, .4, .2), (5.1, .2, .12))), .002), .001, 1.2)
def saugen(s=.6): t = zeit(s); return sanft(formen(rausch(s, 'sg'), glocke(lambda u: 400 + 2400 * np.clip(u / s, 0, 1) ** 2, .35)) * (t / s) ** 2, .02, .02)
def plopp(s=.2, f=420): t = zeit(s); return sanft(np.sin(TAU * np.cumsum(f * (1 + 1.6 * np.minimum(1, t / .05))) / SR) * np.exp(-t / .028), .002, .05)


# ------------------------------------------------------------ Feuer, Licht, Glas
def flamme(s=6.):
    """Kleine Laternenflamme: leises Flackern, ab und zu ein Knistern."""
    x = np.stack([band(rausch(s, 'fm', k), 90, 620, 1) for k in (0, 1)]) * (.25 + wandern(s, 9, 'fm') ** 2); return sanft(x + koerner(s, 2.2, moden(.02, ((3100, .002, 1), (5200, .0015, .6)), .0003), 'fk') * .6, .2, .3)
def streichholz(s=1.8, brennt=1.2):
    """Anreißen, Aufflammen, Brennen."""
    t = zeit(s); x = band(rausch(s, 'sh'), 2400, 9500) * np.where(t < .16, (t / .16) ** .6, np.exp(-(t - .16) / .05)) * .8; z = np.maximum(0, t - .14); x += formen(rausch(s, 'sz'), glocke(lambda u: 420 + 1900 * np.exp(-np.maximum(0, u - .16) / .10), .7)) * np.where(t > .14, np.minimum(1, z / .03) * (np.exp(-z / .16) + .10), 0) * 1.6; x *= np.where(t > brennt, np.maximum(0, 1 - (t - brennt) / .15), 1); return sanft(x, .004, .1)
def knack(s=.25): return moden(s, ((1700, .004, 1), (3100, .003, .9), (760, .008, .6)), .0002) + hoch(rausch(s, 'kx'), 2500) * np.exp(-zeit(s) / .004) * .5
def pusten(s=.6): return sanft(formen(rausch(s, 'pu'), glocke(lambda t: 2600 * np.exp(-t / .5) + 300, .6)) * np.exp(-zeit(s) / .14), .006, .15)
def erloeschen(s=1.4): t = zeit(s); return sanft(tief(rausch(s, 'el'), 500) * (wandern(s, 14, 'el') ** 2) * (t < .55) + hoch(rausch(s, 'em'), 3000) * np.where(t > .5, np.exp(-(t - .5) / .28), 0) * .16, .03, .3)
def feuer(s=3.):
    """Feuerstoß: tiefes Rauschen, das sich überschlägt, mit Knistern."""
    h = np.minimum(1, zeit(s) / .12); x = np.stack([tief(rausch(s, 'fe', k), 650) * (.5 + wandern(s, 13, 'fe', k)) + .22 * band(rausch(s, 'ff', k), 900, 4200) * (.3 + wandern(s, 22, 'ff', k)) for k in (0, 1)]); return sanft(hoch(x, 45) * h + koerner(s, 45, moden(.03, ((2100, .003, 1), (4300, .002, .7)), .0003), 'fc') * .5, .02, .12)
def lampe_an(s=1.6): return folge(s, (0, .05), lambda i: moden(.5, ((95, .07, 1.2), (310, .05, .8), (890, .04, .5), (2100, .02, .3)), .0008) if i == 0 else sanft(summen(s - .06, 100, .4)[0] * np.exp(-zeit(s - .06) / .5) * .35, .01, .3))
def relais(s=.5, an=1): return moden(s, ((135, .035, 1), (420, .03, .7), (1250, .016, .5), (2600, .008, .3)), .0006) * (1 if an else .7)
def glas_riss(s=1.1):
    r = zufall('gr'); return folge(s, np.sort(r.random(9)) ** 1.6 * .9, lambda i: moden(.16, tuple((r.uniform(2200, 8200), r.uniform(.004, .02), r.uniform(.3, 1)) for _ in range(4)), .0002) * (.35 + .65 * i / 9))
def glasbruch(s=2.6, gross=1.):
    """Erst der Knall, dann hundert Scherben, die auf Metall regnen."""
    r = zufall('gb', s, gross); t = zeit(s); x = stereo(hoch(rausch(s, 'gb'), 1500) * np.exp(-t / .05) * .8 + stoss(210, 60, s, .10) * gross + band(rausch(s, 'gc'), 400, 2500) * np.exp(-t / .04)); m = int(120 * gross) + 20; z = np.minimum(s - .2, .02 + r.exponential(.42, m)); return sanft(x + folge(s, z, lambda i: stereo(moden(.3, tuple((r.uniform(1900, 9800), r.uniform(.01, .07), r.uniform(.3, 1)) for _ in range(3)), .0003) * r.uniform(.05, .32), r.uniform(-1, 1))), .0008, .3)
def laternen_aus(s=3.5, n=26):
    """Laterne um Laterne platzt, Straße für Straße, von nah nach fern und quer durchs Bild."""
    r = zufall('la', n); z = (np.arange(n) / n) ** .85 * (s - .7); return folge(s, z, lambda i: stereo(tief((glasbruch(.5, .25).mean(0) * .5 + .8 * moden(.5, ((180, .05, 1), (1250, .02, .5)))), 9000 - 7200 * i / n) * (1 - .68 * i / n), np.sin(i * 1.9) * .85))
def splittern(s=1.6): return hoch(glasbruch(s, .4), 1400)
def helligkeit(s=3.): t = zeit(s); q = t / s; return sanft(np.stack([sum(a * np.sin(TAU * f * (1 + .0006 * k) * t + k) for f, a in ((880, .3), (1760, .5), (2640, .24), (3520, .22), (5280, .08))) + .5 * hoch(rausch(s, 'hk', k), 3500) * q for k in (0, 1)]) * q ** 1.6, .05, .02)


# ------------------------------------------------------------ Tiere
def knurren(s=1.8, f=52, wild=.4, hall_=0):
    """Großer Wolf: rauer, tiefer Kehllaut."""
    t = zeit(s); h = f * (1 + .10 * np.sin(np.pi * t / s) + .07 * (wandern(s, 24, 'kw', f) - .5)); x = saege(h) * (.55 + .45 * np.sin(TAU * np.cumsum(h / 2) / SR)) + .28 * rausch(s, 'kw', f) * (.5 + .5 * np.sin(TAU * np.cumsum(h) / SR)); y = reso(x, 230, 120) + .9 * reso(x, 480, 200) + .5 * reso(x, 1050, 380) + .22 * reso(x, 2200, 800); y = tief(np.tanh(y * (1.6 + 3 * wild)), 2600); return sanft((y + .5 * tief(x, 110)) * (.6 + .4 * wandern(s, 7, 'kx')), .12, .3)
def bruellen(s=2.4, f=95, gross=1.):
    """Brüllen: Tonhöhe steigt schnell und sackt dann ab."""
    t = zeit(s); q = t / s; h = f / gross ** .5 * (1 + .8 * np.sin(np.pi * np.minimum(1, q * 1.15) ** .6)) * (1 + .09 * (wandern(s, 40, 'br', f) - .5)); x = saege(h) + .7 * saege(h * .503) + .38 * rausch(s, 'br', f) * (.4 + .6 * np.abs(np.sin(TAU * np.cumsum(h / 2) / SR))); o = np.sin(np.pi * np.minimum(1, q * 1.3)); y = (1 - .4 * o) * reso(x, 340 / gross ** .3, 190) + (.4 + .7 * o) * reso(x, 760 / gross ** .3, 300) + .5 * o * reso(x, 1500, 600) + .2 * reso(x, 2900, 1200); return sanft(tief(np.tanh(y * 2.6), 3600) * np.minimum(1, t / .07) * np.maximum(0, 1 - q ** 3), .03, .3)
def biest(s=3.): a = bruellen(s, 62, 2.4); b = bruellen(s, 131, 1.5); c = bruellen(s, 214, 1.); return sanft(np.stack([a + .5 * b + .25 * c, a + .35 * b + .4 * c]) + .6 * tief(rausch(s, 'bi'), 90), .03, .5)
def hecheln(s=2.4, rate=3.4):
    z = np.arange(0, s - .2, .5 / rate); return sanft(folge(s, z, lambda i: band(rausch(.16, 'he', i), (700, 1100)[i % 2], (2300, 3600)[i % 2]) * np.sin(np.pi * zeit(.16) / .16) ** 2 * (1, .6)[i % 2]), .02, .1)
def schnaufen(s=.9): return sanft(formen(rausch(s, 'sn'), glocke(lambda t: 500 + 500 * np.exp(-t / .2), .7)) * np.exp(-zeit(s) / .25) * np.minimum(1, zeit(s) / .05), .02, .2)
def winseln(s=.9): t = zeit(s); q = t / s; x = saege(520 + 300 * np.sin(np.pi * q ** .7) + 14 * np.sin(TAU * 7 * t)); return sanft(reso(x, 900, 260) + .4 * reso(x, 1900, 400), .08, .3)
def schlecken(s=.9):
    """Nasse Riesenzunge quer übers Gesicht."""
    x = formen(rausch(s, 'sl'), glocke(lambda t: 500 + 1900 * np.clip(t / s, 0, 1), .45)) * np.sin(np.pi * np.minimum(1, zeit(s) / s * 1.1)) ** 1.3; r = zufall('sl'); return sanft(x + folge(s, np.sort(r.random(14)) * s * .85, lambda i: plopp(.08, r.uniform(500, 1500)) * r.uniform(.04, .14)), .03, .08)
def schnarchen(s=3.2):
    def f(i):
        if i % 2 == 0: t = zeit(1.25); return sanft((reso(saege(np.full(len(t), 33.) * (1 + .06 * wandern(1.25, 9, 'sr', i))), 260, 130) + .5 * band(rausch(1.25, 'sx', i), 180, 900) * (np.sin(TAU * 33 * t) > 0)) * np.sin(np.pi * t / 1.25), .1, .15)
        t = zeit(.9); return sanft(.16 * np.sin(TAU * np.cumsum(820 - 330 * t) / SR) * np.sin(np.pi * t / .9) + .2 * band(rausch(.9, 'sy', i), 400, 1500) * np.sin(np.pi * t / .9), .1, .2)
    return sanft(folge(s, np.arange(0, s, 1.45), f), .05, .3)
def maus(s=.7, rufe=3, hoehe=1.): r = zufall('ma', rufe, hoehe); return folge(s, np.arange(rufe) * .15 + r.uniform(0, .03, rufe), lambda i: sanft(np.sin(TAU * np.cumsum(hoehe * (2900 + 1100 * np.sin(np.pi * zeit(.085) / .085) + 250 * (i % 2))) / SR) + .25 * np.sin(TAU * np.cumsum(hoehe * 2 * (2900 + 1100 * np.sin(np.pi * zeit(.085) / .085))) / SR), .012, .03))
def baer(s=1.6): return sanft(tief(knurren(s, 41, .05), 900) * (.6 + .4 * np.sin(TAU * 3.1 * zeit(s))), .15, .4)
def geweih(s=1.2): return knarren(s, .55, 3)
def wal(s=4.): t = zeit(s); q = t / s; f = 150 + 110 * np.sin(np.pi * q) + 60 * np.sin(TAU * 1.3 * q); return sanft(np.sin(TAU * np.cumsum(f) / SR) + .35 * np.sin(TAU * np.cumsum(2 * f) / SR) + .12 * np.sin(TAU * np.cumsum(3 * f) / SR), .8, 1.4)
def wachsen(s=.8, tiefe=1.): t = zeit(s); q = t / s; return sanft(.7 * knarren(s, .45 / tiefe, 5) + np.sin(TAU * np.cumsum(70 / tiefe * (1 - .45 * q)) / SR) * q * (1 - q ** 6) * 1.2 + .5 * tief(rausch(s, 'wa', tiefe), 200) * q, .04, .1)


# ------------------------------------------------------------ Menschen
def stimmen(s, n, grund, huell, vokale='aoe', saat=0, wechsel=5., rau=.15):
    """Viele Stimmen ohne Worte. grund(t, r) Tonhöhe, huell(t, r) Lautstärke, r = Zufall der Person."""
    r = zufall('vo', saat, n, s); t = zeit(s); B = {v: np.zeros((2, len(t)), np.float32) for v in vokale}
    for _ in range(n):
        x = (saege(grund(t, r) * (1 + .03 * (wandern(s, 7, saat, r.random()) - .5))) + rau * r.standard_normal(len(t))) * huell(t, r); w = r.uniform(.15, .85) * np.pi / 2; m = int(s * wechsel) + 2; o = r.integers(0, len(vokale), m); i = np.minimum(m - 1, ((t + r.random() * .1) * wechsel).astype(int)); q = o[i]
        for k, v in enumerate(vokale): z = sg.oaconvolve((q == k).astype(np.float32), np.ones(960, np.float32) / 960, 'same') * x; B[v][0] += z * np.cos(w); B[v][1] += z * np.sin(w)
    return sum(np.stack([mund(c, v) for c in b]) for v, b in B.items()) / n ** .5
def _tonlage(r): return r.choice((118, 205, 265)) * r.uniform(.85, 1.2)
def _silben(t, r): f = r.uniform(3.4, 5.2); p = r.random() * 9; g = .5 + .5 * np.sin(TAU * r.uniform(.12, .3) * t + p); return np.clip(np.sin(TAU * f * t + p + 1.4 * np.sin(1.7 * t + p)), 0, 1) * np.clip(g * 2 - .5, 0, 1)
def raunen(s=6., n=26):
    """Gemurmel, aus dem man keine Wörter hört."""
    return sanft(tief(stimmen(s, n, lambda t, r: _tonlage(r) * (1 + .12 * np.sin(t * r.uniform(1, 3) + r.random() * 6)), _silben, 'aoeu', n), 2600) + .15 * np.stack([band(rausch(s, 'ra', k), 300, 1500) for k in (0, 1)]) * .3, .5, .7)
def jubel(s=3.5, n=34):
    def g(t, r): b = _tonlage(r) * 1.7; o = r.uniform(0, .3); return b * (1 + .35 * np.exp(-((t - o - .4) / .5) ** 2) - .12 * t / s)
    def h(t, r): o = r.uniform(0, .45); return np.clip((t - o) / .15, 0, 1) * np.exp(-np.maximum(0, t - o - s * .3) / (s * .28))
    k = band(rausch(.03, 'cl'), 900, 3200) * np.exp(-zeit(.03) / .005); x = stimmen(s, n, g, h, 'aoe', 7, 1.2, .5); a = koerner(s, 240, k, 'cl', huell=np.clip(zeit(s) / .5, 0, 1) * np.clip((s - zeit(s)) / (s * .6), 0, 1)); return sanft(x / np.abs(x).max() + a / np.abs(a).max() * .5, .05, .6)
def klatschen(s=3., rate=60): k = band(rausch(.03, 'cm'), 800, 2800) * np.exp(-zeit(.03) / .006); return sanft(koerner(s, rate, k, 'cm', huell=np.clip(zeit(s) / .3, 0, 1) * np.clip((s - zeit(s)) / (s * .5), 0, 1)), .01, .3)
def aufschrei(s=2., n=30):
    def g(t, r): return _tonlage(r) * r.uniform(1.9, 2.7) * (1 + .22 * np.minimum(1, t / .25) - .25 * np.maximum(0, t - .5) / s)
    return sanft(stimmen(s, n, g, lambda t, r: np.clip((t - r.uniform(0, .18)) / .07, 0, 1) * np.exp(-np.maximum(0, t - .5) / (s * .25)), 'ae', 9, 1., .7), .01, .4)
def staunen(s=1.8, n=30): return sanft(stimmen(s, n, lambda t, r: _tonlage(r) * (1.15 + .22 * np.sin(np.pi * np.minimum(1, t / s * 1.2))), lambda t, r: np.sin(np.pi * np.clip((t - r.uniform(0, .2)) / (s - .25), 0, 1)) ** 1.4, 'oau'[:2], 11, .8, .5), .05, .4)
def lachen(s=2.2, n=26):
    def h(t, r): f = r.uniform(4.3, 5.6); o = r.uniform(0, .3); return np.clip(np.sin(TAU * f * (t - o)), 0, 1) ** .7 * (t > o) * np.exp(-np.maximum(0, t - o) / (s * .42))
    return sanft(stimmen(s, n, lambda t, r: _tonlage(r) * r.uniform(1.3, 1.9) * (1.15 - .3 * t / s), h, 'aae'[1:], 13, 1., .6), .02, .4)
def luftholen(s=.7, n=20): return sanft(np.stack([formen(rausch(s, 'lh', k), glocke(lambda t: 900 + 1700 * np.clip(t / s, 0, 1), .5)) for k in (0, 1)]) * np.sin(np.pi * zeit(s) / s) ** 2, .05, .06)
def husten(s=.9):
    def f(i): t = zeit(.24); x = rausch(.24, 'hu', i) + .8 * saege(170 - 190 * t); return sanft((mund(x, 'a') + .15 * hoch(x, 2400)) * np.exp(-t / .055), .002, .05) * (1, .7)[i]
    return folge(s, (0, .34), f)
def schnuppern(s=.8): return sanft(folge(s, (0, .17, .34, .55), lambda i: band(rausch(.12, 'sp', i), 1500, 5200) * np.sin(np.pi * zeit(.12) / .12) ** 2), .005, .05)
def atem(s=1.6, ein=1): q = zeit(s) / s; return sanft(band(rausch(s, 'at', ein), 500, 3200, 1) * np.sin(np.pi * (q ** (1.4 if ein else .6))) ** 2, .1, .3)
def kinderschlaf(s=6.): return sanft(sum(stereo(folge(s, np.arange(o, s, 3.1), lambda i: atem(1.9, i % 2)), p) for o, p in ((.2, -.7), (1.3, .6), (2.2, -.1))), .3, .5)


# ============================================================ NULL
def chipstuete(s=1.4, saat=0):
    """Folie, die knittert: viele scharfe kleine Knackse in Schüben, dazu etwas Rauschen."""
    h = np.clip(wandern(s, 9, 'ct', saat) * 1.7 - .45, 0, 1) ** 1.5; t = zeit(.03); x = sum(koerner(s, r_, moden(.03, ((f, .0016, 1), (f * 1.63, .0011, .8), (f * 2.3, .0008, .5)), .0001), 'ct', saat, f, huell=h) for f, r_ in ((2300, 190), (3700, 260), (5400, 240))); x += np.stack([hoch(rausch(s, 'cu', saat, k), 3200) * h * wandern(s, 60, 'cu', saat) ** 3 for k in (0, 1)]) * .35; return sanft(x, .005, .08)
def knuspern(s=.9, saat=0):
    """Ein Chip zwischen den Zähnen: ein lauter Biss, dann drei, vier kleinere."""
    r = zufall('kn', saat); z = [0., .20, .37, .55, .70][:max(1, int(s / .19))]
    def biss(i):
        d = .16; x = koerner(d, 300, moden(.02, ((r.uniform(1500, 2300), .0022, 1), (r.uniform(2900, 4200), .0014, .9), (r.uniform(600, 900), .003, .8)), .0001), 'kb', saat, i, huell=np.exp(-zeit(d) / (.05 if i == 0 else .032))); return (x + stereo(band(rausch(d, 'kc', saat, i), 900, 5200) * np.exp(-zeit(d) / .014) * .45)) * (1, .5, .42, .3, .22)[i]
    return sanft(folge(s, z, biss), .0005, .05)
def chip_faellt(s=.9):
    """110: ein einzelner Chip fällt aufs Autoblech, das leiseste Geräusch des Films."""
    return folge(s, (0, .17, .27, .33), lambda i: (moden(.3, ((610, .035, .8), (1430, .022, .6), (3050, .008, 1), (5200, .004, .6)), .0002) + .12 * hoch(rausch(.3, 'cf', i), 2500) * np.exp(-zeit(.3) / .004)) * (1, .42, .22, .12)[i])
def buchstabe(s=1.6, tief_=1.): return sanft(stoss(120 * tief_, 38 * tief_, s, .25, .03) * 1.3 + tief(rausch(s, 'bu2'), 900) * np.exp(-zeit(s) / .03) + .25 * moden(s, ((392 * tief_, .2, 1), (554 * tief_, .16, .8), (1170 * tief_, .06, .4))), .0008, .4)
def kauen(s=1.6, saat=0): return tief(folge(s, np.arange(0, s - .2, .31), lambda i: koerner(.14, 150, moden(.02, ((1100, .003, 1), (2100, .002, .6)), .0002), 'ka', saat, i, huell=np.exp(-zeit(.14) / .04))), 2600)
def strahl(s=4.):
    """Energiestrahl: tiefes Dröhnen, zerrissenes Rauschen, singende Obertöne."""
    t = zeit(s); g = saege(54 * (1 + .03 * np.sin(TAU * 6 * t))) + saege(54.7 + 2 * wandern(s, 4, 'sa')) + .7 * saege(np.full(len(t), 81.3)); o = []
    for k in (0, 1): r = rausch(s, 'sb', k); o.append(np.tanh(2.2 * tief(g, 900) + 1.5 * tief(r, 260) * (.6 + wandern(s, 30, 'sb', k))) + .55 * band(r, 700, 5200) * (.35 + wandern(s, 42, 'sc', k)) + .16 * np.sin(TAU * np.cumsum(1180 + 160 * np.sin(TAU * (.7 + .2 * k) * t) + 60 * wandern(s, 20, 'sd', k)) / SR))
    return sanft(hoch(np.stack(o), 28), .05, .02)
def aufladen(s=1.6):
    t = zeit(s); q = t / s; x = tief(saege(50 * 2 ** (3.2 * q ** 1.6)), 2600) * .5 + .5 * np.sin(TAU * np.cumsum(220 * 2 ** (3 * q ** 1.5)) / SR); return sanft(np.stack([x + .9 * formen(rausch(s, 'al', k), glocke(lambda u: 300 * 12 ** np.clip(u / s, 0, 1), .5)) for k in (0, 1)]) * (.08 + q ** 2), .1, .01)
def explosion(s=4.5, gross=1.):
    t = zeit(s); k = stoss(120, 27, s, .9 * gross, .09) * 1.4 + .8 * stoss(70, 21, s, 1.3 * gross, .2); x = np.stack([k + 2.6 * tief(rausch(s, 'ex', c), 210) * np.exp(-t / (.75 * gross)) + 1.1 * band(rausch(s, 'ey', c), 200, 2600) * np.exp(-t / .16) + .5 * hoch(rausch(s, 'ez', c), 2500) * np.exp(-t / .035) for c in (0, 1)]); return sanft(np.tanh(1.3 * hoch(x, 22)) + truemmer(s, 1., 3) * np.clip((t - .35) * 2, 0, 1) * .5, .001, s * .4)
def druckwelle(s=2.6): t = zeit(s); return sanft(np.stack([2 * tief(formen(rausch(s, 'dw', k), glocke(lambda u: 60 + 1500 * np.exp(-((u - .28) / .22) ** 2), .9)), 3200) for k in (0, 1)]) * np.minimum(1, t / .22) ** 2 * np.exp(-np.maximum(0, t - .3) / .6) + stoss(70, 24, s, .6, .12), .02, .8)
def truemmer(s=3., dicht=1., saat=0):
    """Steine und Beton, die fallen und nachrutschen."""
    h = np.exp(-zeit(s) / (s * .38)); x = sum(koerner(s, n * dicht, moden(.12, ((f, .016, 1), (f * 1.7, .01, .7), (f * 3.1, .005, .4)), .0006), 'tm', saat, f, huell=h) * g for f, n, g in ((130, 9, 1.3), (290, 16, 1.), (620, 24, .6), (1500, 34, .28))); return sanft(x + np.stack([tief(rausch(s, 'tn', saat, k), 380) * h * (.3 + wandern(s, 7, 'tn', saat, k)) for k in (0, 1)]) * .8, .01, s * .3)
def brand(s=10.):
    """Große Feuer in der Ferne: Fauchen, Knacken."""
    x = np.stack([band(rausch(s, 'bd', k), 55, 520, 1) * (.35 + .9 * wandern(s, 4, 'bd', k) ** 1.5) + .1 * band(rausch(s, 'be', k), 700, 3000, 1) * wandern(s, 9, 'be', k) for k in (0, 1)]); return sanft(x + koerner(s, 9, moden(.04, ((1250, .004, 1), (2700, .002, .6)), .0003), 'bf') * .55, .5, .7)
def monsteratem(s=3.4, f=36): t = zeit(s); h = np.sin(np.pi * np.clip(t / s, 0, 1)) ** 1.3; x = np.stack([formen(rausch(s, 'mo', k, f), glocke(lambda u: 170 + 260 * np.sin(np.pi * np.clip(u / s, 0, 1)), .6)) for k in (0, 1)]) * 1.4; g = tief(saege(f * (1 + .12 * wandern(s, 20, 'mp', f))) * (.3 + .7 * wandern(s, 26, 'mq', f) ** 2), 520); return sanft((x + g * .9) * h, .1, .4)
def monsterschritt(s=2.2): return sanft(stoss(85, 24, s, .34, .05) * 1.5 + tief(rausch(s, 'ms'), 260) * np.exp(-zeit(s) / .22) + truemmer(s, .6, 8).mean(0) * .35, .001, .6)
def kristall(s=2.5, f=880., saat=0):
    """Glas, das singt: schwebende, nicht ganz reine Teiltöne."""
    t = zeit(s); o = np.zeros((2, len(t)))
    for i, (m, a) in enumerate(((1, 1), (2.76, .5), (5.4, .24), (1.503, .35), (8.9, .08))): r = zufall('kr', saat, i); o += np.stack([a * np.sin(TAU * f * m * (1 + d) * t + r.random() * 6) for d in (.0008, -.0011)]) * np.exp(-t / (s * .45 / m ** .5))
    return sanft(o, .004, s * .4)
def kristallschweben(s=8., f=293.66): t = zeit(s); return sanft(np.stack([sum(a * np.sin(TAU * f * m * t + p + k) * (.5 + .5 * np.sin(TAU * w * t + p + k)) for m, a, w, p in ((2, 1, .13, 0), (3, .6, .19, 2), (4.02, .5, .11, 4), (6, .25, .23, 1), (9.01, .1, .31, 3))) for k in (0, 1)]), 1., 1.2)
def lichtsaeule(s=3.5):
    """Das Licht schießt hoch: Schlag, Rauschen nach oben, strahlender Akkord."""
    t = zeit(s); q = t / s; a = sum(g * np.sin(TAU * f * t + f) for f, g in ((233.1, .5), (349.2, .5), (466.2, .7), (587.3, .6), (932.3, .4), (1174.7, .25), (1864.7, .12))) * np.minimum(1, t / .25) * (1 - .6 * q); return sanft(np.stack([a * .45 + 1.1 * formen(rausch(s, 'ls2', k), glocke(lambda u: 250 * 20 ** np.clip(u / .9, 0, 1), .6)) * np.exp(-t / (s * .4)) for k in (0, 1)]) + tiefschlag(s) * .9, .004, s * .4)
def system(s=.9, art=0):
    """Ein Fenster des Systems. 0 blau: zwei klare Glastöne aufwärts · 1 rot: dieselben, tief und verstimmt abwärts · 2 schwarz: fast nur Tiefe · 3 schließt sich"""
    def ton(f, d, v=0.): return stereo(moden(s, ((f, d, 1), (f * 2.003, d * .6, .35), (f * 3.01, d * .3, .14)) + (((f * (1 + v), d, .9), (f * 1.498, d * .7, .4)) if v else ()), .004), 0)
    if art == 0: return sanft(folge(s, (0, .085), lambda i: ton((1174.7, 1760.)[i], .22) * .9), .001, .2)
    if art == 1: x = folge(s, (0, .11), lambda i: ton((311.1, 220.)[i], .30, .031)); return sanft(np.tanh(1.8 * x) * (.75 + .25 * np.sign(np.sin(TAU * 31 * zeit(s)))) + stoss(95, 48, s, .2) * .5, .001, .25)
    if art == 2: return sanft(stereo(stoss(90, 29, s, .9, .1)) * 1.2 + folge(s, (0, .16), lambda i: ton((146.8, 103.8)[i], .7, .017)) * .5, .002, .5)
    return sanft(folge(s, (0, .07), lambda i: ton((1318.5, 880.)[i], .10) * .7), .001, .2)
def tippen(s=1.5, rate=7): r = zufall('ti', s); return folge(s, np.cumsum(r.uniform(.6, 1.5, int(s * rate)) / rate), lambda i: moden(.03, ((2900 + 200 * (i % 3), .002, 1), (1400, .003, .7)), .0003))
def zaehler(s=1.2, rate=24): return folge(s, np.arange(0, s - .03, 1 / rate), lambda i: moden(.03, ((1568 if i % 2 else 1760, .006, 1),), .0006))
def warnton(s=3., f=466.2, takt=.62):
    """Alarm des Dungeons: zwei Töne im Abstand eines Tritonus."""
    def ruf(i): d = takt * .8; t = zeit(d); return sanft(np.tanh(1.6 * tief(saege(np.where(t < d / 2, f, f / 2 ** .5)) + saege(np.where(t < d / 2, f, f / 2 ** .5) * 1.007), 1500)), .012, .06)
    return sanft(folge(s, np.arange(0, s - takt * .8, takt), ruf), .002, .05)
def feuerball(s=1.3, gross=1.):
    """Fliegt heran und wird größer: faucht, steigt an, endet abrupt (Kael lehnt ihn ab)."""
    t = zeit(s); q = t / s; return sanft(np.stack([(formen(rausch(s, 'fb', gross, k), glocke(lambda u: 240 + 900 * np.clip(u / s, 0, 1) ** 2, .8)) * 1.5 + .7 * gross * tief(rausch(s, 'fc2', k), 190)) * (.55 + .6 * wandern(s, 26, 'fd', k)) for k in (0, 1)]) * (.25 + .75 * q ** 1.6) + koerner(s, 60, moden(.03, ((1900, .003, 1), (3900, .002, .7)), .0003), 'fe2') * .4, .03, .008)
def zuenden(s=.9): t = zeit(s); return sanft(np.stack([formen(rausch(s, 'zu', k), glocke(lambda u: 300 + 1500 * np.exp(-np.abs(u - .1) / .12), .8)) for k in (0, 1)]) * np.minimum(1, t / .07) * np.exp(-np.maximum(0, t - .1) / .22) * 1.6 + stoss(130, 50, s, .1) * .7, .004, .3)
def weg(s=.5):
    """Etwas hört auf zu existieren: ein winziger umgekehrter Zug, dann Leere."""
    t = zeit(s); q = t / s; return sanft(np.stack([formen(rausch(s, 'wg', k), glocke(lambda u: 2600 * .08 ** np.clip(u / s, 0, 1), .5)) for k in (0, 1)]) * q ** 2 * .8 + .3 * np.sin(TAU * np.cumsum(420 * .12 ** q) / SR) * q, .01, .004)
def eis(s=1.8):
    """Eis kriecht: dichtes Knistern, hohe kleine Brüche, ein kalter Ton."""
    h = np.clip(zeit(s) / (s * .3), 0, 1) * np.clip((s - zeit(s)) / (s * .5), 0, 1); x = koerner(s, 130, moden(.05, ((3300, .005, 1), (5200, .004, .8), (7900, .002, .5)), .0002), 'ei', huell=h) + koerner(s, 14, moden(.16, ((1700, .02, 1), (2900, .016, .8), (4600, .01, .5)), .0003), 'ej', huell=h) * 1.3; return sanft(x + .12 * kristall(s, 1480., 4) * h, .01, .2)
def eisspeer(s=.8, saat=0): t = zeit(s); return sanft(wischer(s, 5200, 900, .35, .4) * .8 + np.pad(kristall(.6, 2100. + 170 * saat, saat), ((0, 0), (0, max(0, len(t) - n_(.6)))))[:, :len(t)] * .22, .003, .15)
def schwebe(s=6.):
    """Alles schwebt: kein Boden mehr, langsames Wogen, feines Klirren."""
    t = zeit(s); return sanft(np.stack([sum(a * np.sin(TAU * f * t * (1 + .001 * k) + 2 * np.sin(TAU * w * t + k)) for f, a, w in ((55, 1, .21), (82.5, .6, .17), (110.4, .4, .31), (165.3, .2, .27))) * (.7 + .3 * np.sin(TAU * .4 * t + k)) for k in (0, 1)]) + koerner(s, 2.2, moden(.5, ((3100, .09, 1), (4700, .05, .5)), .004), 'sw') * .10, .7, .6)
def portal(s=8.): t = zeit(s); return sanft(np.stack([formen(rausch(s, 'po2', k), glocke(lambda u: 520 + 300 * np.sin(TAU * .33 * u + k * 1.6), .35)) * 1.3 + .22 * sum(np.sin(TAU * f * t + 3 * np.sin(TAU * w * t + k)) for f, w in ((110, .5), (164.8, .33), (220.5, .41), (329, .27))) for k in (0, 1)]), .6, .7)
def durchgehen(s=1.1): return sanft(wischer(s, 1900, 220, .45, .6) + .35 * np.stack([np.sin(TAU * np.cumsum(260 * 2 ** (1.6 * np.sin(np.pi * zeit(s) / s))) / SR) * np.sin(np.pi * zeit(s) / s) ** 2] * 2), .01, .2)
def tropfen(s=9., rate=.9): r = zufall('tp', s); return sanft(folge(s, np.sort(r.random(max(2, int(s * rate)))) * (s - .5), lambda i: stereo(plopp(.25, r.uniform(620, 1500)) * r.uniform(.3, 1), r.uniform(-.8, .8))), .01, .2)
def viech(s=.7, saat=0):
    """Kleines Monster: freches Quäken."""
    r = zufall('vi', saat); d = s; t = zeit(d); q = t / d; x = saege(r.uniform(330, 520) * (1 + .5 * np.sin(np.pi * q ** .6) - .4 * q) * (1 + .12 * np.sin(TAU * r.uniform(24, 40) * t))) + .3 * rausch(d, 'vi', saat); return sanft(reso(x, 900 * r.uniform(.8, 1.3), 300) + .8 * reso(x, 2100 * r.uniform(.8, 1.2), 420), .015, .12)
def beben(s=4.): t = zeit(s); return sanft(np.stack([2.4 * tief(rausch(s, 'bb', k), 75, 3) * (.5 + wandern(s, 11, 'bb', k)) + .5 * tief(rausch(s, 'bc', k), 300) * wandern(s, 17, 'bc', k) ** 2 for k in (0, 1)]) + truemmer(s, .7, 5) * .4, .15, .7)
def steintuer(s=3.4, schlag=1):
    """Tonnen von Stein schieben sich über Stein, am Schluss ein Schlag."""
    t = zeit(s); e = s - (1. if schlag else .15); m = np.clip(t / .3, 0, 1) * (t < e) * np.clip((e - t) / .08, 0, 1); x = np.stack([(1.6 * tief(rausch(s, 'sx', k), 160) + .8 * band(rausch(s, 'sy2', k), 180, 1100) * wandern(s, 38, 'sy', k) ** 1.5) * m for k in (0, 1)]); k_ = knarren(max(.5, e), .28, 9); x[:, :len(k_)] += k_ * .8; y = tiefschlag(1.); i = n_(e); x[:, i:i + len(y)] += 1.5 * schlag * y[:x.shape[1] - i]; return sanft(x, .05, .4)
def schwarzfeuer(s=8.): x = brand(s); return sanft(np.stack([tief(x[k], 420) * 1.3 + .5 * formen(rausch(s, 'sq', k), glocke(lambda t: 150 + 80 * np.sin(TAU * .6 * t + k), .25)) for k in (0, 1)]), .5, .7)
def schnippen(s=.4): w = rausch(s, 'sni'); t = zeit(s); return sanft((reso(w, 2100, 480) * 2.4 + .8 * reso(w, 3700, 900)) * np.exp(-t / .012) + .6 * moden(s, ((1120, .014, 1), (2260, .01, .8)), .0004), .0005, .05)
def aufprall(s=2.4): return sanft(stereo(stoss(150, 38, s, .2, .03) * 1.5 + tief(rausch(s, 'ap'), 700) * np.exp(-zeit(s) / .06) * 1.2) + truemmer(s, 1.3, 7) * .7, .0008, .6)
METALL = ((1, 1., 1.), (2.32, .8, .72), (3.91, .62, .6), (5.13, .5, .42), (6.84, .36, .36), (8.77, .25, .22), (11.3, .16, .14))
def klinge(s=3.5, f=523., hart=1., saat=0):
    """Stahl, der singt. Jeder Teilton doppelt und leicht verstimmt, darum schwebt der Nachklang."""
    r = zufall('kl', saat); t = zeit(s); o = np.zeros((2, len(t)), np.float32)
    for m, d, a in METALL:
        g = f * m * r.uniform(.985, 1.015)
        for k in (0, 1): o[k] += sum(a * .5 * np.sin(TAU * g * (1 + v) * t + r.random() * 6) for v in (-.0009 - .0004 * k, .0011)) * np.exp(-t / (d * s * .30))
    return sanft(o * np.minimum(1, t / .0006) + hart * (hoch(rausch(s, 'klh', saat), 2800) * np.exp(-t / .004) * 1.2 + band(rausch(s, 'klm', saat), 700, 3000) * np.exp(-t / .012) * .5), .0003, s * .3)
def fingerschlag(s=4.5):
    """616: das Schwert trifft zwei Finger. Ein einziger harter Schlag, darunter ein trockener Stoß, danach singt der Stahl und verklingt ganz allein."""
    x = klinge(s, 392., 1.5, 3) + .55 * klinge(s, 587.3, .6, 5) + .25 * klinge(s, 1244.5, .2, 6); t = zeit(s); return sanft(x * .8 + stoss(190, 44, s, .11, .018) * 2.2 + band(rausch(s, 'fs'), 250, 1600) * np.exp(-t / .016) * 1.6, .0002, 1.5)
def saus(s=.5): return wischer(s, 4200, 500, .8, .4, -.3, .1)
def schwerter_heben(s=3., n=90):
    """Tausend Klingen lösen sich aus dem Boden."""
    r = zufall('sh2', n); z = np.sort(r.random(n) ** .7) * (s - .8); return sanft(folge(s, z, lambda i: klinge(.8, r.uniform(500, 1500), .5, i % 17) * r.uniform(.15, .7) * np.array([[r.uniform(.2, 1)], [r.uniform(.2, 1)]], np.float32)) + .8 * hoch(grollen(s, 90), 24) * 1.2, .05, .4)
def schwertsturm(s=2.5, n=130): r = zufall('ss2', n); z = np.sort(r.random(n) ** .8) * (s - .3); return sanft(folge(s, z, lambda i: wischer(.34, r.uniform(2600, 6500), 500, .6, .4, r.uniform(-1, 1), r.uniform(-1, 1)) * r.uniform(.3, 1)) + folge(s, z[::4], lambda i: klinge(.5, r.uniform(700, 1700), .3, i % 13) * .16), .1, .006)
def ting(s=1.8, f=1760.): return klinge(s, f, .25, 11)
def klirren(s=2.2, n=26): r = zufall('kli', n); return sanft(folge(s, np.sort(r.random(n) ** 1.6) * (s - .6), lambda i: klinge(.7, r.uniform(600, 2000), .8, i) * r.uniform(.2, .9) * np.array([[r.uniform(.2, 1)], [r.uniform(.2, 1)]], np.float32)), .001, .4)
def grosse_glocke(s=8., f=73.42):
    """719: der eine Glockenschlag, der durch die ganze Dimension geht. Grundton D."""
    t = zeit(s); o = np.zeros((2, len(t)))
    for i, (m, d, a) in enumerate(((1, 1, 1.), (2, .8, .9), (2.4, .6, .75), (3, .5, .5), (4, .42, .62), (5.33, .3, .32), (6.02, .24, .28), (8.1, .16, .2), (10.9, .1, .12))):
        r = zufall('gg', i); o += np.stack([a * np.sin(TAU * f * m * (1 + v) * t + r.random() * 6) for v in (.0006, -.0007)]) * np.exp(-t / (d * s * .36))
    return sanft(o * np.minimum(1, t / .004) + 1.6 * stoss(110, 34, s, .5, .06) + band(rausch(s, 'gh'), 300, 2200) * np.exp(-t / .03) * .7, .001, s * .4)
def risse(s=3.5): r = zufall('ri'); return sanft(folge(s, np.sort(r.random(34)) * (s - .5), lambda i: stereo(glas_riss(.5) * .5 + .9 * moden(.5, ((r.uniform(180, 420), .03, 1), (r.uniform(700, 1500), .015, .7)), .0004), r.uniform(-.9, .9)) * r.uniform(.3, 1)) + .6 * beben(s), .01, .7)
def ketten(s=2., saat=0):
    """Rote Ketten schießen heran und spannen sich."""
    r = zufall('kt', saat); z = np.arange(0, s - .25, .035) ; return sanft(folge(s, z, lambda i: klinge(.22, r.uniform(700, 1500), .8, i % 11) * r.uniform(.25, .8) * np.array([[r.uniform(.3, 1)], [r.uniform(.3, 1)]], np.float32)), .01, .2)
def kette_bricht(s=3.2): r = zufall('kz'); return sanft(stereo(stoss(170, 36, s, .3, .03) * 1.6) + klinge(s, 246.9, 1.6, 21) * .8 + folge(s, [.12 + .09 * i + r.uniform(0, .05) for i in range(16)], lambda i: klinge(.6, r.uniform(500, 1300), .8, i) * .5 * .88 ** i), .0004, .8)
def aufloesung(s=4.): h = np.clip(zeit(s) / .5, 0, 1) * np.clip((s - zeit(s)) / (s * .7), 0, 1); return sanft(np.stack([formen(rausch(s, 'au', k), glocke(lambda t: 700 * 7 ** np.clip(t / s, 0, 1), .5)) for k in (0, 1)]) * h * .9 + glitzern(s - 1.2, 14, .5, .5)[:, :n_(s)] * .5, .2, .8)
def splitter_faellt(s=1.6): return folge(s, (0, .48, .76, .84, .89), lambda i: (moden(.5, ((2637 + 90 * i, .07, 1), (4980, .04, .6), (7300, .02, .35), (880, .012, .7)), .0003) + .5 * stoss(260, 120, .5, .012)) * (1, .55, .34, .14, .08)[i])
def handy(s=.9): return sanft(tief(np.sign(np.sin(TAU * 155 * zeit(s))) * .4 + np.sin(TAU * 155 * zeit(s)), 700) * (.6 + .4 * np.sin(TAU * 21 * zeit(s))), .02, .05)
def reissverschluss(s=.6): return sanft(band(rausch(s, 'rv'), 1500, 6000) * (.5 + .5 * np.sign(np.sin(TAU * np.cumsum(90 + 120 * zeit(s) / s) / SR))) * np.sin(np.pi * zeit(s) / s), .01, .04)
def blitz_weiss(s=2.): return sanft(helligkeit(.5)[:, :n_(.5)] if s < .5 else np.pad(einsaugen(.5), ((0, 0), (0, n_(s) - n_(.5)))) * .5 + np.pad(np.stack([tief(rausch(s - .5, 'bw', k), 5200) for k in (0, 1)]) * np.exp(-zeit(s - .5) / .22) + .6 * stoss(140, 40, s - .5, .3), ((0, 0), (n_(.5), 0)))[:, :n_(s)], .01, .4)


def hole(name, **kw):
    """Geräusch aus dem Zwischenspeicher oder neu gerechnet, immer Stereo-tauglich."""
    return merke(('ger', QUELLE, name, kw), lambda: globals()[name](**kw))


QUELLE = quelltext('klang.py', 'geraeusche.py')

if __name__ == '__main__':
    import inspect, soundfile as sf, time
    if len(sys.argv) > 1 and sys.argv[1] != '--neu': x = np.atleast_2d(globals()[sys.argv[1]](*[float(q) for q in sys.argv[2:]])); os.makedirs(HIER + '/pruefung', exist_ok=True); sf.write(HIER + '/pruefung/%s.wav' % sys.argv[1], (x / np.abs(x).max() * .5).T, SR); sys.exit()
    nein = {'saege', 'mund', 'koerner', 'folge', 'stoss', 'stimmen', 'hole'}; nur = '--neu' in sys.argv
    for k, f in list(globals().items()):
        if inspect.isfunction(f) and f.__module__ == '__main__' and k[0] != '_' and k not in nein:
            t = time.time(); x = f(); s = np.abs(x).max(); print('%-14s %-10s %5.1f s  Stärke %6.1f  Spitze %6.1f  Rand %.4f/%.4f  %.1f s%s' % (k, x.shape, x.shape[-1] / SR, staerke(x), 20 * np.log10(s), np.abs(x[..., :3]).max() / s, np.abs(x[..., -3:]).max() / s, time.time() - t, '  FEHLER' if not np.isfinite(x).all() else ''))
