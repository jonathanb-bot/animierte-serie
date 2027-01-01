"""Zeichnet die aufgemalten Gesichter als zwei Bildtafeln: Augen und Münder (je 4 x 2 Felder)."""
import os
from PIL import Image, ImageDraw

F, SS = 512, 2
AUGEN = ['offen', 'zu', 'froh', 'genervt', 'wuetend', 'schock', 'sterne', 'kneif']
MUND = ['strich', 'o', 'laecheln', 'traurig', 'welle', 'grins', 'schrei', 'schief']
S = (12, 12, 16, 255)


def _tafel(namen, mal):
    im = Image.new('RGBA', (F * 4 * SS, F * 2 * SS), (0, 0, 0, 0))
    for i, n in enumerate(namen):
        feld = Image.new('RGBA', (F * SS, F * SS), (0, 0, 0, 0))
        mal(ImageDraw.Draw(feld), n)
        im.paste(feld, ((i % 4) * F * SS, (i // 4) * F * SS))
    return im.resize((F * 4, F * 2), Image.LANCZOS)


def _p(x, y): return (x * F * SS, y * F * SS)


def _oval(d, x, y, rx, ry, f): d.ellipse([*_p(x - rx, y - ry), *_p(x + rx, y + ry)], fill=f)


def _linie(d, pkt, b, f=S):
    q = [_p(*p) for p in pkt]; w = int(b * F * SS)
    d.line(q, fill=f, width=w, joint='curve')
    for x, y in (q[0], q[-1]): d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=f)


def _bogen(x0, x1, y, h, n=24):
    return [(x0 + (x1 - x0) * i / n, y - h * (1 - (2 * i / n - 1) ** 2)) for i in range(n + 1)]


def augen(d, n):
    for s in (-1, 1):
        x, y = 0.5 + s * 0.165, 0.475
        if n == 'offen':
            _oval(d, x, y, .056, .096, S); _oval(d, x - .016, y - .045, .014, .022, (255, 255, 255, 235))
        elif n == 'zu': _linie(d, _bogen(x - .06, x + .06, y, -.03), .02)
        elif n == 'froh': _linie(d, _bogen(x - .06, x + .06, y + .02, .06), .022)
        elif n == 'genervt':
            _oval(d, x, y + .006, .056, .086, S)
            d.rectangle([*_p(x - .09, y - .1), *_p(x + .09, y - .008)], fill=(0, 0, 0, 0))
            _linie(d, [(x - .076, y - .01), (x + .076, y - .01)], .024)
        elif n == 'wuetend':
            _oval(d, x, y + .014, .054, .084, S); _linie(d, [(x - s * .085, y - .078), (x + s * .078, y - .150)], .032)
        elif n == 'schock':
            _oval(d, x, y, .088, .098, S); _oval(d, x, y, .072, .082, (255, 255, 255, 255)); _oval(d, x, y, .026, .030, S)
        elif n == 'sterne':
            _oval(d, x, y, .060, .098, (235, 246, 255, 255))
        elif n == 'kneif':
            _linie(d, [(x - s * .05 * -1, y - .045), (x - s * .05, y), (x - s * .05 * -1, y + .045)], .022)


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
    elif n == 'schief': _linie(d, [(x - .045, y + .012), (x + .06, y - .014)], .021)


def tafeln(ordner):
    os.makedirs(ordner, exist_ok=True)
    a, m = os.path.join(ordner, 'augen.png'), os.path.join(ordner, 'mund.png')
    if not (os.path.exists(a) and os.path.exists(m)):
        _tafel(AUGEN, augen).save(a); _tafel(MUND, mund).save(m)
    return a, m


if __name__ == '__main__':
    print(tafeln(os.path.join(os.path.dirname(__file__), '..', 'texturen')))
