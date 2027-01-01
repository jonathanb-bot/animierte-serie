"""Prüft die Mischung und malt Übersichten nach ton/pruefung/ (braucht zusätzlich matplotlib).
python ton/pruefen.py [--von 601 --bis 618] [--platzhalter ordner]"""
import argparse
from mischen import *


def bericht(r, u):
    V, M, G, X, a = r['stimme'], r['musik'], r['geraeusche'], r['ton'], r['a']; n = X.shape[1]; m = n * CR // SR + 1; ok = True
    def zeile(gut, s): nonlocal ok; ok &= bool(gut); print(('ok     ' if gut else 'FEHLER ') + s)
    l = lufs(X); fein = max(np.abs(sg.resample_poly(X[:, i:i + 20 * SR], 4, 1, axis=1)).max() for i in range(0, n, 20 * SR)); zeile(20 * np.log10(fein) < -1, 'Spitze %.2f dBTP' % (20 * np.log10(fein))); print('       Lautheit %.1f LUFS, Stimme allein %.1f. Leiser als −16 ist so gewollt: Jonathan will die Stimme unbearbeitet, also ohne Begrenzer' % (l, lufs(V))); zeile(l < -14.5, 'nicht zu laut')
    ev, em, eg = (energie(x, m) for x in (V, M, G)); D = []
    for e in u.plan:
        if e['nr'] in r['art']: i, j = int((e['von'] - a) * CR), int((e['von'] + e['sprich'] - a) * CR); D.append((e['nr'], *(10 * np.log10(max(1e-12, ev[i:j].mean()) / max(1e-12, x[i:j].mean())) for x in (em, eg, em + eg))))
    D = np.array(D); zeile(D[:, 1].min() >= 10, 'Abstand Stimme–Musik je Satz: kleinster %.1f dB (Satz %d), Mittel %.1f' % (D[:, 1].min(), D[D[:, 1].argmin(), 0], np.median(D[:, 1]))); print('       Abstand Stimme–Geräusche: kleinster %.1f dB (Satz %d), Mittel %.1f · zusammen kleinster %.1f' % (D[:, 2].min(), D[D[:, 2].argmin(), 0], np.median(D[:, 2]), D[:, 3].min()))
    print('       ohne hörbare Musik (Abstand > 35 dB): ' + ', '.join('%d' % q[0] for q in D if q[1] > 35))
    for (x, y) in plan.STILLE:
        i, j = (int((u.am(*q) - a + d) * SR) for q, d in ((x, .05), (y, -.05)))
        if 0 <= i < j <= n: s = 20 * np.log10(max(1e-7, np.sqrt(((M + G)[:, i:j] ** 2).mean()))); zeile(s < -70, 'Stille %s %s: %.2f s, Musik+Geräusche %.0f dBFS' % (x[0], x[1], u.am(*y) - u.am(*x), s))
    # Klicks: sehr kurze Ausreißer in den höchsten Höhen der Musik
    h = np.abs(hoch(M, 14000, 4)).max(0); w = 48; k = len(h) // w; h = h[:k * w].reshape(k, w).max(1); um = sg.medfilt(h, 41) + 2e-4; z = np.nonzero((h > um * 14) & (h > .004))[0]; holz = [(q.a, q.b + 1) for q in noten.stuecke(u) if q.name in ('ticken', 'fuenf_sekunden', 'gelaechter')]; z = np.array([q for q in z if not any(x <= a + q * .001 <= y for x, y in holz)])      # Holzblock und Xylofon klicken mit Absicht
    zeile(len(z) < 3, 'Klicks in der Musik: %d %s' % (len(z), [round(float(a + q * .001), 2) for q in z[:8]])); zeile(np.isfinite(X).all() and abs(X.mean()) < 1e-3, 'kein Gleichanteil, keine Fehlwerte')
    # Löcher: Stellen ohne Stimme, an denen gar nichts klingt, obwohl keine Stille geplant ist
    s = glaetten(em + eg, .3) + ev; leer = 10 * np.log10(s + 1e-12) < -62; L = []; i = 0
    while i < m:
        if leer[i]:
            j = i
            while j < m and leer[j]: j += 1
            if j - i > .5 * CR: L.append((round(a + i / CR, 1), round((j - i) / CR, 1)))
            i = j
        i += 1
    print('       ganz leise Stellen ab 0,5 s (Filmsekunde, Dauer):', L); return ok, D


def bilder(r, u, zeilen=6):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    os.makedirs(HIER + '/pruefung', exist_ok=True); X, a = r['ton'], r['a']; L = X.shape[1] / SR; zeilen = min(zeilen, max(1, int(np.ceil(L / 60)))); d = L / zeilen; m = X.shape[1] * CR // SR + 1; E = {k: 10 * np.log10(glaetten(energie(r[k], m), .1) + 1e-9) for k in ('stimme', 'musik', 'geraeusche')}
    for name, hoehe in (('pegel', 2.2), ('spektrum', 2.6)):
        f, ax = plt.subplots(zeilen, 1, figsize=(22, hoehe * zeilen), squeeze=False)
        for i, x in enumerate(ax[:, 0]):
            if name == 'pegel':
                for k, c in (('stimme', '#999999'), ('musik', '#1f77d0'), ('geraeusche', '#e07a10')): x.plot(a + np.arange(m) / CR, E[k], color=c, lw=.9, label=k)
                x.set_ylim(-70, 0); x.grid(alpha=.3)
            else: y = (r['musik'] + r['geraeusche']).mean(0)[int(i * d * SR):int((i + 1) * d * SR)][::2]; x.specgram(y + 1e-9, NFFT=2048, Fs=SR // 2, noverlap=1024, xextent=(a + i * d, a + (i + 1) * d), vmin=-130, vmax=-45, cmap='magma'); x.set_yscale('symlog', linthresh=200); x.set_ylim(20, 12000)
            x.set_xlim(a + i * d, a + (i + 1) * d)
            for e in u.plan:
                if a + i * d <= e['von'] < a + (i + 1) * d: x.axvline(e['von'], color='k' if name == 'pegel' else 'w', lw=.5, alpha=.5); x.text(e['von'], x.get_ylim()[1], str(e['nr']), fontsize=8, va='bottom')
        if name == 'pegel': ax[0, 0].legend(loc='lower right', fontsize=8)
        f.tight_layout(); f.savefig(HIER + '/pruefung/%s.png' % name, dpi=75); plt.close(f)


if __name__ == '__main__':
    p = argparse.ArgumentParser(); p.add_argument('--von', type=int); p.add_argument('--bis', type=int); p.add_argument('--platzhalter'); p.add_argument('--stimme-db', type=float); q = p.parse_args(); u = Uhr(); r = mischen(u, q.von, q.bis, q.platzhalter, q.stimme_db); ok, D = bericht(r, u); bilder(r, u); print('Bilder in ton/pruefung/'); sys.exit(0 if ok else 1)
