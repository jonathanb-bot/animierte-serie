"""Mal-Filter (Jonathan 25.12.: „alles machen“ – gemalt wirkende Hintergründe für den sauberen Anime-Look).
Macht aus Fotos, Poly-Haven-Panoramen und Bodentexturen Bilder, die wie gemalte Anime-Hintergründe wirken:
verallgemeinerter Kuwahara-Filter (ruhige, runde Farbflächen mit klaren Kanten, wie Pinselstriche), dann Farbe und Kontrast leicht anheben.
Die Figuren bleiben scharf und sauber – gemalt wird nur der Hintergrund, wie im echten Anime.

  python3 block/malen.py <ein.jpg> <aus.jpg> [--breite 4096] [--radius 6] [--durchgaenge 2] [--farbe 1.12] [--kontrast 1.06] [--stufen 0]

  Panorama:  python3 block/polyhaven.py panorama the_sky_is_on_fire
             python3 block/malen.py block/assets/polyhaven/panorama/the_sky_is_on_fire.jpg block/assets/gemalt/himmel_feuer.jpg
  Boden:     python3 block/malen.py block/assets/polyhaven/texturen/rock_ground/rock_ground_farbe_1k.jpg block/assets/gemalt/boden_fels.jpg --breite 1024 --radius 4

Ränder werden umlaufend behandelt: Panoramen bleiben ringsum nahtlos, kachelnde Texturen kacheln weiter."""
import argparse, os
import numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter


def kuwahara(bild, r):
    """Klassischer Kuwahara-Filter: je Bildpunkt das Mittel des Viertels (von vier) mit der kleinsten Helligkeitsstreuung."""
    k, h = r + 1, max(1, r // 2)
    hell = bild @ np.array([0.299, 0.587, 0.114], np.float32)
    box = lambda a: uniform_filter(a, size=k, mode="wrap")
    mittel = np.stack([box(bild[..., c]) for c in range(3)], -1)
    mh = box(hell); streu = box(hell * hell) - mh * mh
    schub = lambda a, dy, dx: np.roll(a, (dy, dx), axis=(0, 1))
    viertel = [(-h, -h), (-h, h), (h, -h), (h, h)]
    s = np.stack([schub(streu, dy, dx) for dy, dx in viertel])
    wahl = np.argmin(s, axis=0)
    aus = np.zeros_like(bild)
    for i, (dy, dx) in enumerate(viertel):
        aus += schub(mittel, dy, dx) * (wahl == i)[..., None]
    return aus


def kuwahara_rund(bild, r=8, sektoren=8, q=8.0):
    """Verallgemeinerter Kuwahara (Papari u. a.): 8 weiche Kreissektoren statt 4 Quadrate → runde Pinselflächen ohne Kästchen.
    Faltung über FFT (umlaufend), Gewicht je Sektor 1 / (1 + Streuung^q) – der ruhigste Sektor bestimmt die Farbe."""
    H, W, _ = bild.shape
    y, x = np.mgrid[-r:r + 1, -r:r + 1].astype(np.float64)
    rad, winkel = np.hypot(x, y), np.arctan2(y, x)
    gauss = np.exp(-rad ** 2 / (2 * (r / 2.2) ** 2)) * (rad <= r + 0.5)
    def fft_kern(k):
        g = np.zeros((H, W)); ys, xs = np.nonzero(k)
        g[(ys - r) % H, (xs - r) % W] = k[ys, xs]; return np.fft.rfft2(g)
    b64 = bild.astype(np.float64)
    F1 = [np.fft.rfft2(b64[..., c]) for c in range(3)]; F2 = [np.fft.rfft2(b64[..., c] ** 2) for c in range(3)]
    zaehler = np.zeros_like(b64); nenner = np.zeros((H, W))
    for i in range(sektoren):
        d = np.angle(np.exp(1j * (winkel - i * 2 * np.pi / sektoren)))
        k = gauss * np.exp(-d ** 2 / (2 * (np.pi / sektoren) ** 2)); k[r, r] = gauss[r, r] / sektoren; k /= k.sum(); K = fft_kern(k)
        m = np.stack([np.fft.irfft2(F1[c] * K, s=(H, W)) for c in range(3)], -1)
        v = np.stack([np.fft.irfft2(F2[c] * K, s=(H, W)) for c in range(3)], -1) - m * m
        a = 1.0 / (1.0 + (255 * np.sqrt(np.clip(v, 0, None).sum(-1))) ** q)
        zaehler += a[..., None] * m; nenner += a
    return (zaehler / np.maximum(nenner, 1e-300)[..., None]).astype(np.float32)


def malen(bild, radius=6, durchgaenge=2, farbe=1.12, kontrast=1.06, stufen=0, rund=True):
    x = bild
    for i in range(durchgaenge):
        ri = max(2, round(radius * (0.6 ** i)))
        x = kuwahara_rund(x, ri) if rund else kuwahara(x, ri)
    hell = (x @ np.array([0.299, 0.587, 0.114], np.float32))[..., None]
    x = hell + (x - hell) * farbe                                   # Sättigung
    x = 0.5 + (x - 0.5) * kontrast                                  # Kontrast um die Mitte
    if stufen:
        x = np.round(x * stufen) / stufen                           # Farbstufen (Poster-Look), meist aus lassen
    return np.clip(x, 0, 1)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("ein"); a.add_argument("aus")
    a.add_argument("--breite", type=int, default=4096); a.add_argument("--radius", type=int, default=6); a.add_argument("--durchgaenge", type=int, default=2)
    a.add_argument("--farbe", type=float, default=1.12); a.add_argument("--kontrast", type=float, default=1.06); a.add_argument("--stufen", type=int, default=0)
    a.add_argument("--eckig", action="store_true", help="klassischer Kuwahara (schneller, aber Kästchen)")
    o = a.parse_args()
    im = Image.open(o.ein).convert("RGB")
    if im.width > o.breite:
        im = im.resize((o.breite, round(im.height * o.breite / im.width)), Image.LANCZOS)
    x = malen(np.asarray(im, np.float32) / 255, o.radius, o.durchgaenge, o.farbe, o.kontrast, o.stufen, rund=not o.eckig)
    os.makedirs(os.path.dirname(os.path.abspath(o.aus)), exist_ok=True)
    Image.fromarray((x * 255 + 0.5).astype(np.uint8)).save(o.aus, quality=92)
    print(f"gemalt: {o.aus} ({im.width}×{im.height}, Radius {o.radius}, {o.durchgaenge} Durchgänge)")
