# Rohbild aus kulisse.html → „gemalter“ Look wie im Vorbild: weiche Details, warmes Licht, leichtes Leuchten, Vignette
import sys, numpy as np
from PIL import Image, ImageFilter
for k in sys.argv[1:]:
    im = Image.open(f"hg/roh_{k}.png").convert("RGB")
    w, h = im.size
    weich = im.filter(ImageFilter.GaussianBlur(w / 900)).filter(ImageFilter.UnsharpMask(radius=w / 400, percent=60, threshold=2))
    a = np.asarray(weich).astype(np.float32) / 255
    hell = np.clip((a.mean(2, keepdims=True) - 0.85) / 0.15, 0, 1) * a
    glow = np.asarray(Image.fromarray((hell * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(w / 40))).astype(np.float32) / 255
    a = a + glow * 0.22
    a = a * np.array([1.04, 1.0, 0.92])                               # warm
    lum = a.mean(2, keepdims=True); a = lum + (a - lum) * 0.88          # leicht entsättigt
    a = np.clip((a - 0.5) * 1.06 + 0.5, 0, 1)
    yy, xx = np.mgrid[0:h, 0:w]; r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    a = a * (1 - 0.28 * np.clip(r - 0.55, 0, 1) ** 1.5)[..., None]
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f"hg/{k}.jpg", quality=95)
    print(k, "ok")
