"""Zeichnet die aufgemalten Gesichter als zwei Bildtafeln: Augen (je Augenfarbe eine) und Münder, je 4 x 4 Felder."""
import os
from PIL import Image, ImageDraw

F, SS = 512, 2
AUGEN = ['offen', 'zu', 'froh', 'genervt', 'wuetend', 'schock', 'sterne', 'kneif', 'muede', 'braue', 'weit', 'angst', 'links', 'rechts', 'ernst', 'leer']
MUND = ['strich', 'o', 'laecheln', 'traurig', 'welle', 'grins', 'schrei', 'schief', 'a', 'e', 'zaehne', 'smirk', 'kau', 'kau2', 'schmoll', 'klein']
S = (12, 12, 16, 255)
IRIS = {'schwarz': None, 'grau': ((92, 100, 116), (178, 188, 204)), 'eis': ((40, 128, 205), (160, 226, 255)), 'gold': ((170, 96, 10), (255, 205, 84)), 'braun': ((88, 44, 18), (176, 104, 52)), 'rot': ((150, 10, 14), (255, 84, 60))}


def _tafel(namen, mal, *mehr):
    im = Image.new('RGBA', (F * 4 * SS, F * 4 * SS), (0, 0, 0, 0))
    for i, n in enumerate(namen):
        feld = Image.new('RGBA', (F * SS, F * SS), (0, 0, 0, 0))
        mal(ImageDraw.Draw(feld), n, *mehr)
        im.paste(feld, ((i % 4) * F * SS, (i // 4) * F * SS))
    return im.resize((F * 4, F * 4), Image.LANCZOS)


def _p(x, y): return (x * F * SS, y * F * SS)


def _oval(d, x, y, rx, ry, f): d.ellipse([*_p(x - rx, y - ry), *_p(x + rx, y + ry)], fill=f)


def _linie(d, pkt, b, f=S):
    q = [_p(*p) for p in pkt]; w = int(b * F * SS)
    d.line(q, fill=f, width=w, joint='curve')
    for x, y in (q[0], q[-1]): d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=f)


def _bogen(x0, x1, y, h, n=24):
    return [(x0 + (x1 - x0) * i / n, y - h * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]


def auge(d, x, y, iris, rx=.060, ry=.096, blick=0., pupille=1.0, weiss=False, oben=None):
    """Ein Auge mit Lidstrich, Farbring, Pupille und zwei Glanzpunkten. oben = Kante, ab der das Lid alles darüber verdeckt."""
    if weiss: _oval(d, x, y, rx, ry, S); _oval(d, x, y + .004, rx - .014, ry - .014, (250, 250, 252, 255))
    else: _oval(d, x, y, rx, ry, S)
    if iris:
        u, h = iris; ix, iy = ((rx - .011, ry - .013) if not weiss else (.036 * pupille, .046 * pupille)); ox = x + blick
        if weiss: _oval(d, ox, y, ix + .006, iy + .006, S)
        _oval(d, ox, y + .006, ix, iy, (*u, 255))
        for k in range(14):       # unten heller
            q = k / 13; c = tuple(int(u[j] + (h[j] - u[j]) * q) for j in range(3)); _oval(d, ox, y + .006 + iy * (.10 + .30 * q), ix * (.92 - .30 * q), iy * (.84 - .36 * q), (*c, 255))
        _oval(d, ox, y - .002, ix * .46, iy * .52, S)
    elif weiss: _oval(d, x + blick, y, .026 * pupille, .030 * pupille, S)
    ox = x + blick * .6
    if not weiss: _oval(d, ox - .020, y - .040, .017, .024, (255, 255, 255, 245)); _oval(d, ox + .020, y + .046, .009, .012, (255, 255, 255, 170))
    elif pupille > .8: _oval(d, x + blick - .012, y - .016, .009, .011, (255, 255, 255, 245))
    if oben is not None: d.rectangle([*_p(x - .11, y - .16), *_p(x + .11, oben)], fill=(0, 0, 0, 0)); _linie(d, [(x - rx - .016, oben), (x + rx + .016, oben)], .024)


def augen(d, n, iris=None, braue=(30, 24, 26)):
    B = (*braue, 255)
    for s in (-1, 1):
        x, y = 0.5 + s * 0.165, 0.475; yb = y - .138
        def br(a, b, dick=.018): _linie(d, [(x - s * .062, yb + a), (x + s * .062, yb + b)], dick, B)      # a = innen, b = außen
        if n == 'offen': auge(d, x, y, iris); br(.004, .004)
        elif n == 'zu': _linie(d, _bogen(x - .06, x + .06, y + .02, -.03), .02); br(.014, .010)
        elif n == 'froh': _linie(d, _bogen(x - .06, x + .06, y + .03, .06), .022); br(-.006, .006)
        elif n == 'genervt': auge(d, x, y + .010, iris, oben=y - .022); br(.034, .030)
        elif n == 'muede': auge(d, x, y + .016, iris, oben=y + .030); br(.036, .046)
        elif n == 'wuetend': auge(d, x, y + .012, iris); d.polygon([_p(x - s * .09, y - .12), _p(x + s * .10, y - .16), _p(x + s * .10, y - .085), _p(x - s * .09, y - .028)], fill=(0, 0, 0, 0)); _linie(d, [(x - s * .078, y - .030), (x + s * .080, y - .090)], .034, B)
        elif n == 'ernst': auge(d, x, y + .006, iris, oben=y - .052); br(.040, .012, .022)
        elif n == 'schock': auge(d, x, y, iris, .088, .100, weiss=True, pupille=.62); br(-.030, -.024)
        elif n == 'weit': auge(d, x, y, iris, .076, .104, weiss=True, pupille=1.05); br(-.022, -.016)
        elif n == 'angst': auge(d, x, y + .004, iris, .078, .092, weiss=True, pupille=.72); br(-.030, .024)
        elif n == 'braue':
            if s > 0: auge(d, x, y, iris); _linie(d, _bogen(x - .066, x + .066, yb - .016, .026), .020, B)
            else: auge(d, x, y + .010, iris, oben=y - .022); br(.034, .030)
        elif n in ('links', 'rechts'): auge(d, x, y + .006, iris, .064, .088, blick=.024 if n == 'links' else -.024, weiss=True, pupille=1.1, oben=y - .030); br(.026, .022)      # links = von der Figur aus (im Bild rechts)
        elif n == 'sterne': _oval(d, x, y, .060, .098, (235, 246, 255, 255))
        elif n == 'kneif': _linie(d, [(x - s * .05 * -1, y - .045), (x - s * .05, y), (x - s * .05 * -1, y + .045)], .022); br(.030, .0)
        elif n == 'leer': _oval(d, x, y, .056, .092, S); br(.0, .008)


def mund(d, n):
    x, y = 0.5, 0.685
    R, Z = (200, 30, 30, 255), (244, 120, 120, 255)
    if n == 'strich': _linie(d, [(x - .05, y), (x + .05, y)], .021)
    elif n == 'o': _oval(d, x, y, .072, .056, S); _oval(d, x, y, .050, .036, R)
    elif n == 'laecheln': _linie(d, _bogen(x - .09, x + .09, y, -.04), .022)
    elif n == 'traurig': _linie(d, _bogen(x - .09, x + .09, y + .01, .045), .022)
    elif n == 'welle':
        _linie(d, [(x - .1, y + .012), (x - .066, y - .018), (x - .033, y + .014), (x, y - .018), (x + .033, y + .014), (x + .066, y - .018), (x + .1, y + .012)], .021)
    elif n == 'grins':
        q = _bogen(x - .11, x + .11, y - .03, -.1); d.polygon([_p(*p) for p in q], fill=S)
        q = _bogen(x - .09, x + .09, y - .018, -.072); d.polygon([_p(*p) for p in q], fill=R)
        _oval(d, x, y + .03, .038, .016, Z)
    elif n == 'schrei':
        _oval(d, x, y + .012, .078, .088, S); _oval(d, x, y + .014, .058, .068, R); _oval(d, x, y + .05, .034, .024, Z)
    elif n == 'a': _oval(d, x, y + .006, .064, .066, S); _oval(d, x, y + .010, .046, .046, R); _oval(d, x, y + .036, .028, .016, Z)
    elif n == 'e':
        q = _bogen(x - .082, x + .082, y - .020, -.072); d.polygon([_p(*p) for p in q], fill=S); _linie(d, q, .018); q = _bogen(x - .064, x + .064, y - .010, -.044); d.polygon([_p(*p) for p in q], fill=R)
        d.rectangle([*_p(x - .060, y - .022), *_p(x + .060, y - .006)], fill=(250, 250, 250, 255))
    elif n == 'zaehne':
        d.rounded_rectangle([*_p(x - .092, y - .034), *_p(x + .092, y + .034)], int(.030 * F * SS), fill=S); d.rounded_rectangle([*_p(x - .076, y - .020), *_p(x + .076, y + .020)], int(.016 * F * SS), fill=(250, 250, 250, 255)); _linie(d, [(x - .07, y), (x + .07, y)], .008)
        for k in (-.045, -.015, .015, .045): _linie(d, [(x + k, y - .018), (x + k, y + .018)], .006)
    elif n == 'smirk': _linie(d, [(x - .060, y + .006), (x - .01, y + .012), (x + .045, y - .002), (x + .078, y - .028)], .022)
    elif n in ('kau', 'kau2'): k = 1 if n == 'kau' else -1; _linie(d, [(x - .040, y + .004 * k), (x, y - .008 * k), (x + .040, y + .008 * k)], .022); _linie(d, _bogen(x + k * .118 - .018, x + k * .118 + .018, y - .004, .022), .012)
    elif n == 'schmoll': _linie(d, _bogen(x - .045, x + .045, y + .008, .026), .022)
    elif n == 'klein': _oval(d, x, y, .040, .030, S); _oval(d, x, y, .024, .016, R)
    elif n == 'schief': _linie(d, [(x - .045, y + .012), (x + .06, y - .014)], .021)


def tafeln(ordner, iris='schwarz'):
    os.makedirs(ordner, exist_ok=True)
    a, m = os.path.join(ordner, 'augen_%s.png' % iris), os.path.join(ordner, 'mund.png')
    for p, mach in ((a, lambda: _tafel(AUGEN, augen, IRIS[iris])), (m, lambda: _tafel(MUND, mund))):
        if not os.path.exists(p): t = p + '.%d.png' % os.getpid(); mach().save(t); os.replace(t, p)
    return a, m


if __name__ == '__main__':
    for i in IRIS: print(tafeln(os.path.join(os.path.dirname(__file__), '..', 'texturen'), i))
