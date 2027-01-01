"""Nachbearbeitung: Glühen, Farbstich, Vignette, leichte Schärfe. Braucht nur numpy und Pillow."""
import sys, os
import numpy as np
from PIL import Image, ImageFilter


def nachbearbeiten(ein, aus=None, gluehen=.55, saettigung=1.06, kontrast=1.05, vignette=.28, kuehl=.018, blitz=0.0, schwarz=0.0, toenung=None):
    """toenung=((r, g, b), staerke) färbt das ganze Bild, blitz und schwarz blenden zu Weiß oder Schwarz."""
    im = Image.open(ein).convert('RGB'); w, h = im.size
    a = np.asarray(im, np.float32) / 255
    hell = np.clip((a.max(2, keepdims=True) - .74) / .26, 0, 1) ** 1.3 * a
    g = np.zeros_like(a)
    for teil, r, st in ((2, 5, .55), (4, 9, .45), (8, 14, .40)):
        k = Image.fromarray((np.clip(hell, 0, 1) * 255).astype(np.uint8)).resize((w // teil, h // teil), Image.BILINEAR).filter(ImageFilter.GaussianBlur(r * w / 1280 * .8))
        g += np.asarray(k.resize((w, h), Image.BICUBIC), np.float32) / 255 * st
    a = 1 - (1 - a) * (1 - np.clip(g * gluehen, 0, .95))
    l = (a * (.2126, .7152, .0722)).sum(2, keepdims=True)
    a = l + (a - l) * saettigung
    a = (a - .42) * kontrast + .42
    a += (1 - np.clip(l * 2.2, 0, 1)) * np.array([-.35, .15, 1.0], np.float32) * kuehl + np.clip(l * 2 - 1, 0, 1) * np.array([1, .3, -.8], np.float32) * kuehl * .8
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); d = ((x / w - .5) ** 2 * 1.25 + (y / h - .5) ** 2) * 2
    a *= (1 - vignette * np.clip(d - .12, 0, 1) ** 1.2)[..., None]
    if toenung:
        c, st = toenung; l = (a * (.2126, .7152, .0722)).sum(2, keepdims=True); a = a * (1 - st) + st * np.clip(l * 1.9, 0, 1.3) * np.array(c, np.float32)
    if blitz: a = a + (1 - a) * blitz
    if schwarz: a = a * (1 - schwarz)
    im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).filter(ImageFilter.UnsharpMask(1.1, 45, 2))
    im.save(aus or ein); return aus or ein


if __name__ == '__main__':
    for p in sys.argv[1:]: nachbearbeiten(p, os.path.splitext(p)[0] + '_f.png')
