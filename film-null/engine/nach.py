"""Nachbearbeitung: Glühen, Farbstich, Vignette, leichte Schärfe, feines Korn. Rechnet in Gleitkomma, damit dunkle Himmel keine Streifen bekommen."""
import sys, os
import numpy as np
from PIL import Image, ImageFilter


def laden(pfad):
    """Bild als Feld (Höhe, Breite, 3) mit Werten 0..1. 16-Bit-PNG liest Blender, alles andere Pillow."""
    try: import bpy
    except ImportError: return np.asarray(Image.open(pfad).convert('RGB'), np.float32) / 255
    b = bpy.data.images.load(pfad); b.colorspace_settings.name = 'Non-Color'; w, h = b.size; a = np.empty(w * h * b.channels, np.float32); b.pixels.foreach_get(a); k = b.channels; bpy.data.images.remove(b)
    return a.reshape(h, w, k)[::-1, :, :3].copy()


def _weich(a, r):
    """Weichzeichnen eines Feldes mit drei Kastenfiltern pro Richtung (nahezu Gauß), ohne 8-Bit-Umweg."""
    r = max(1, int(round(r)))
    for achse in (0, 1):
        for _ in range(3):
            n = a.shape[achse]; p = [(0, 0)] * a.ndim; p[achse] = (r + 1, r); c = np.cumsum(np.pad(a, p, 'edge'), achse, dtype=np.float64)
            o, u = [slice(None)] * a.ndim, [slice(None)] * a.ndim; o[achse] = slice(2 * r + 1, 2 * r + 1 + n); u[achse] = slice(0, n); a = ((c[tuple(o)] - c[tuple(u)]) / (2 * r + 1)).astype(np.float32)
    return a


def _gross(a, w, h):
    return np.stack([np.asarray(Image.fromarray(a[..., i], 'F').resize((w, h), Image.BICUBIC)) for i in range(a.shape[2])], 2)


def nachbearbeiten(ein, aus=None, gluehen=.55, saettigung=1.06, kontrast=1.05, vignette=.28, kuehl=.018, blitz=0.0, schwarz=0.0, toenung=None, korn=.006, saat=0):
    """ein = Datei oder Feld. toenung=((r, g, b), staerke) färbt das ganze Bild, blitz und schwarz blenden zu Weiß oder Schwarz."""
    a = laden(ein) if isinstance(ein, str) else ein; aus = aus or ein; h, w = a.shape[:2]
    hell = np.clip((a.max(2, keepdims=True) - .74) / .26, 0, 1) ** 1.3 * a; g = np.zeros_like(a)
    for teil, r, st in ((2, 5, .55), (4, 9, .45), (8, 14, .40)):
        H, W = h // teil * teil, w // teil * teil; k = hell[:H, :W].reshape(H // teil, teil, W // teil, teil, 3).mean((1, 3)); g += np.clip(_gross(_weich(k, r * w / 1280 * .8), w, h), 0, 1) * st
    a = 1 - (1 - a) * (1 - np.clip(g * gluehen, 0, .95))
    l = (a * (.2126, .7152, .0722)).sum(2, keepdims=True); a = l + (a - l) * saettigung; a = (a - .42) * kontrast + .42
    a = a + (1 - np.clip(l * 2.2, 0, 1)) * np.array([-.35, .15, 1.0], np.float32) * kuehl + np.clip(l * 2 - 1, 0, 1) * np.array([1, .3, -.8], np.float32) * kuehl * .8
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); d = ((x / w - .5) ** 2 * 1.25 + (y / h - .5) ** 2) * 2; a = a * (1 - vignette * np.clip(d - .12, 0, 1) ** 1.2)[..., None]
    if toenung:
        c, st = toenung; l = (a * (.2126, .7152, .0722)).sum(2, keepdims=True); a = a * (1 - st) + st * np.clip(l * 1.9, 0, 1.3) * np.array(c, np.float32)
    a = a + .42 * (a - _weich(a, 1)) * np.clip(a.max(2, keepdims=True) * 4, 0, 1)
    if blitz: a = a + (1 - a) * blitz
    if schwarz: a = a * (1 - schwarz)
    z = np.random.default_rng(saat); a = np.clip(a, 0, 1)
    if korn: a = a + z.normal(0, korn, (h, w, 1)).astype(np.float32) * np.clip(1.15 - a.mean(2, keepdims=True), .2, 1) * (a.max(2, keepdims=True) > .004) * (1 - blitz) * (1 - schwarz)
    a = np.clip(a * 255 + z.random((h, w, 3), np.float32), 0, 255.99).astype(np.uint8); im = Image.fromarray(a)
    im.save(aus, **(dict(quality=95, subsampling=0) if aus.lower().endswith(('.jpg', '.jpeg')) else dict(compress_level=3))); return aus


if __name__ == '__main__':
    for p in sys.argv[1:]: nachbearbeiten(p, os.path.splitext(p)[0] + '_f.png')
