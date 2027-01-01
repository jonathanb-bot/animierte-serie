"""Rendert und schneidet den ganzen Film. Alles lässt sich jederzeit abbrechen und mit demselben Befehl fortsetzen.

python film.py stand                                wie viele Bilder fertig sind
python film.py messen [--breite 1920]               rendert ein paar Bilder und schätzt die Dauer für den ganzen Film
python film.py rendern [1-149] [--breite 1280] [--proben 24] [--prozesse 2] [--teil 2/5] [--neu 64,70-72]
python film.py schnitt [1-149] [--ziel raus/film.mp4] [--tonlos]
python film.py alles                                rendern und danach schneiden
python film.py ablauf 64-70 [--takt 6] [--prozesse 3]   Bewegungsprüfung: kleine Bildstreifen nach raus/ablauf/NNN.jpg

Bilder liegen in raus/bilder/NNN/0000.jpg (ein Ordner pro Satz), der Ton kommt aus ton/film.wav (python ton/mischen.py)."""
import argparse, glob, importlib, json, os, shutil, signal, subprocess, sys, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from zeitplan import zeitplan, FPS
STANDARD = os.path.join(H, 'raus', 'bilder')


def nummern(s):
    out = []
    for x in s.split(','): a, _, b = x.partition('-'); out += range(int(a), int(b or a) + 1)
    return out


def dauer(s): return '%d h %02d min' % (s // 3600, s % 3600 // 60) if s >= 3600 else '%d min %02d s' % (s // 60, s % 60)


def teil(plan, t):
    """Teilt die Sätze gleichmäßig auf mehrere Rechner auf: t = '2/5' ist der zweite von fünf."""
    i, n = map(int, t.split('/')); last = [0] * n; zu = {}
    for e in sorted(plan, key=lambda e: -e['bilder']): k = last.index(min(last)); last[k] += e['bilder']; zu[e['nr']] = k
    return [e for e in plan if zu[e['nr']] == i - 1]


def szenen_laden():
    for p in sorted(glob.glob(os.path.join(H, 'szenen', 'k*.py'))): importlib.import_module('szenen.' + os.path.basename(p)[:-3])
    from engine import regie; return regie


def fertig(ordner, e):
    d = os.path.join(ordner, '%03d' % e['nr']); return sum(os.path.exists(os.path.join(d, '%04d.jpg' % i)) for i in range(e['bilder'])) if os.path.isdir(d) else 0


def sperre(ordner, nr):
    """Ein Satz gehört immer nur einem Prozess."""
    os.makedirs(ordner, exist_ok=True)
    try: f = os.open(os.path.join(ordner, '%03d.sperre' % nr), os.O_CREAT | os.O_EXCL | os.O_WRONLY); os.write(f, str(os.getpid()).encode()); os.close(f); return True
    except FileExistsError: return False


def rendern(a, plan):
    if a.prozesse > 1 or not a.kind:
        for p in glob.glob(os.path.join(a.ordner, '*.sperre')): os.remove(p)
        for nr in nummern(a.neu) if a.neu else []: shutil.rmtree(os.path.join(a.ordner, '%03d' % nr), ignore_errors=True)
    if a.prozesse > 1:
        bef = [sys.executable, os.path.abspath(__file__), 'rendern', a.saetze or '1-999', '--breite', str(a.breite), '--proben', str(a.proben), '--geraet', a.geraet, '--ordner', a.ordner, '--wisch', str(a.wisch), '--kind'] + (['--teil', a.teil] if a.teil else [])
        L = []
        def halt(*_):   # Anhalten beendet auch die Helfer
            for p in L: p.terminate()
            sys.exit(1)
        signal.signal(signal.SIGTERM, halt)
        for _ in range(a.prozesse): L.append(subprocess.Popen(bef)); time.sleep(2)
        try: return max(p.wait() for p in L)
        except KeyboardInterrupt: halt()
    regie = szenen_laden(); gesamt = sum(e['bilder'] for e in plan); t0 = time.time(); vorher = sum(fertig(a.ordner, e) for e in plan); schlecht = []; fehlt = [e['nr'] for e in plan if e['nr'] not in regie.SZENEN]
    if fehlt: print('Ohne Szene:', fehlt, flush=True)

    def melden(e, k, n, s):
        if k % 12 and k < n: return
        da = sum(fertig(a.ordner, x) for x in plan) if k == n else None
        if da is None: print('  Satz %d  Bild %d/%d  %.1f s/Bild' % (e['nr'], k, n, s), flush=True)
        else: neu_ = max(1, da - vorher); print('Satz %d fertig. %d von %d Bildern (%.0f %%), noch ca. %s' % (e['nr'], da, gesamt, 100 * da / gesamt, dauer((time.time() - t0) / neu_ * (gesamt - da))), flush=True)
    for e in plan:
        if e['nr'] not in regie.SZENEN or not regie.offen(a.ordner, e) or not sperre(a.ordner, e['nr']): continue
        try: regie.satz_rendern(e, a.ordner, a.breite, a.proben, a.geraet, a.wisch, melden)
        except KeyboardInterrupt: raise
        except Exception as x: import traceback; schlecht.append(e['nr']); print('FEHLER in Satz %d: %s' % (e['nr'], traceback.format_exc()[-1200:]), flush=True)
    if schlecht: print('Fehlgeschlagen:', schlecht, flush=True)
    return 1 if schlecht else 0


def ablauf(a, plan):
    """Kleine Bildstreifen pro Satz, mehrere Sätze gleichzeitig."""
    ziel = a.ordner if a.ordner != STANDARD else os.path.join(H, 'raus', 'ablauf')
    if a.prozesse > 1:
        L = [subprocess.Popen([sys.executable, os.path.abspath(__file__), 'ablauf', ','.join(str(e['nr']) for e in plan[i::a.prozesse]), '--takt', str(a.takt), '--breite', str(a.breite), '--proben', str(a.proben), '--ordner', ziel]) for i in range(a.prozesse) if plan[i::a.prozesse]]; return max(p.wait() for p in L)
    regie = szenen_laden(); c = 0
    for e in plan:
        if e['nr'] not in regie.SZENEN: print('Satz %d hat noch keine Szene' % e['nr']); continue
        t0 = time.time()
        try: p = regie.ablauf(e, ziel, a.takt, min(a.breite, 480), min(a.proben, 8)); print('%s  %.0f s' % (p, time.time() - t0), flush=True)
        except Exception: import traceback; c = 1; print('FEHLER in Satz %d: %s' % (e['nr'], traceback.format_exc()[-900:]), flush=True)
    return c


def messen(a, plan):
    """Rendert fünf kurze Proben, schätzt die Dauer und legt Probebilder nach raus/probe/."""
    regie = szenen_laden(); import bpy, tempfile; z = []; d = tempfile.mkdtemp(); pr = os.path.join(H, 'raus', 'probe'); os.makedirs(pr, exist_ok=True)
    for nr in [n for n in (4, 37, 64, 78, 95) if n in regie.SZENEN]:
        e = next(x for x in plan if x['nr'] == nr); zeiten = []; t0 = time.time(); regie.satz_rendern(e, d, a.breite, a.proben, a.geraet, a.wisch, lambda e, k, n, s: zeiten.append(s), nur=range(8, 13)); bau = time.time() - t0 - sum(zeiten); z.append((sum(zeiten[1:]) / 4, bau))
        shutil.copy(os.path.join(d, '%03d' % nr, '0012.jpg'), os.path.join(pr, '%03d.jpg' % nr)); print('Satz %d: Aufbau %.0f s, %.1f s pro Bild' % (nr, bau, z[-1][0]), flush=True)
    shutil.rmtree(d); m = dict(breite=a.breite, proben=a.proben, bild=sum(x for x, _ in z) / len(z), bau=sum(x for _, x in z) / len(z), geraet=bpy.context.scene.cycles.device, blender=bpy.app.version_string); n = sum(e['bilder'] for e in plan)
    json.dump(m, open(os.path.join(H, 'raus', 'messung.json'), 'w')); print('Gerät: %s, Blender %s, %d x %d, %d Proben. Ganzer Film (%d Bilder): ca. %s' % (m['geraet'], m['blender'], a.breite, a.breite * 9 // 16, a.proben, n, dauer(stunden(m, a.breite, plan) * 3600)))


def stunden(m, b, plan):
    """Geschätzte Dauer bei Breite b: rund 0,5 s pro Bild hängen nicht an der Auflösung, der Rest wächst mit der Bildfläche."""
    fest = min(m['bild'], .5); return ((fest + (m['bild'] - fest) * (b / m['breite']) ** 2) * sum(e['bilder'] for e in plan) + m['bau'] * len(plan)) / 3600


def passende_breite(max_h):
    """Größte Auflösung, die laut letzter Messung in max_h Stunden fertig wird. Die Wahl bleibt danach fest, damit alle Bilder gleich groß sind."""
    p = os.path.join(H, 'raus', 'messung.json'); m = json.load(open(p))
    if 'wahl' not in m: m['wahl'] = next((b for b in (1920, 1600) if stunden(m, b, zeitplan()) <= max_h), 1280); json.dump(m, open(p, 'w'))
    print('Auflösung: %d x %d, geschätzt %s' % (m['wahl'], m['wahl'] * 9 // 16, dauer(stunden(m, m['wahl'], zeitplan()) * 3600)), flush=True); return m['wahl']


def ffmpeg():
    p = shutil.which('ffmpeg')
    if p: return p
    import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()


def schnitt(a, plan):
    """Alle Bilder der Reihe nach in ffmpeg schieben und den Ton dazulegen."""
    luecken = [(e['nr'], e['bilder'] - fertig(a.ordner, e)) for e in plan if fertig(a.ordner, e) < e['bilder']]
    if luecken: print('Es fehlen noch Bilder (Satz, Anzahl):', luecken); return 1
    ton = os.path.join(H, 'ton', 'film.wav'); ziel = a.ziel or os.path.join(H, 'raus', 'film.mp4'); os.makedirs(os.path.dirname(os.path.abspath(ziel)), exist_ok=True); von, lang = plan[0]['von'], sum(e['bilder'] for e in plan) / FPS
    bef = [ffmpeg(), '-y', '-v', 'error', '-stats', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', str(FPS), '-i', '-'] + ([] if a.tonlos else ['-ss', '%.4f' % von, '-t', '%.4f' % lang, '-i', ton, '-c:a', 'aac', '-b:a', '256k'])
    filt = ['scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=lanczos'] if not a.gross else ['scale=%d:-2:in_range=full:out_range=tv:out_color_matrix=bt709:flags=lanczos' % a.gross]
    bef += ['-vf', ','.join(filt + ['format=yuv420p']), '-c:v', 'libx264', '-preset', 'slow', '-crf', str(a.crf), '-x264-params', 'aq-mode=3:aq-strength=0.9:deblock=-1,-1', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-movflags', '+faststart', '-t', '%.4f' % lang, ziel]
    p = subprocess.Popen(bef, stdin=subprocess.PIPE)
    for e in plan:
        for i in range(e['bilder']): p.stdin.write(open(os.path.join(a.ordner, '%03d' % e['nr'], '%04d.jpg' % i), 'rb').read())
    p.stdin.close(); c = p.wait(); print('Film: %s (%s)' % (ziel, dauer(lang)) if not c else 'ffmpeg meldet Fehler %d' % c); return c


if __name__ == '__main__':
    q = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); q.add_argument('was', choices=('stand', 'messen', 'ablauf', 'rendern', 'schnitt', 'alles')); q.add_argument('saetze', nargs='?')
    for n, art, std in (('breite', int, 1280), ('proben', int, 24), ('prozesse', int, 1), ('wisch', int, 6), ('crf', int, 16), ('gross', int, 0), ('takt', int, 6), ('max-stunden', float, 14)): q.add_argument('--' + n, type=art, default=std)
    for n, std in (('geraet', 'AUTO'), ('ordner', STANDARD), ('teil', ''), ('neu', ''), ('ziel', '')): q.add_argument('--' + n, default=std)
    for n in ('tonlos', 'kind'): q.add_argument('--' + n, action='store_true')
    a = q.parse_args(); plan = zeitplan()
    if a.was == 'ablauf' and '--breite' not in sys.argv: a.breite = 320
    if a.was == 'ablauf' and '--proben' not in sys.argv: a.proben = 3
    if a.saetze: w = set(nummern(a.saetze)); plan = [e for e in plan if e['nr'] in w]
    if a.teil: plan = teil(plan, a.teil)
    if a.was == 'stand':
        da = sum(fertig(a.ordner, e) for e in plan); n = sum(e['bilder'] for e in plan); print('%d von %d Bildern fertig (%.1f %%), Filmlänge %s' % (da, n, 100 * da / n, dauer(n / FPS))); sys.exit(0)
    if a.was == 'messen': sys.exit(messen(a, plan))
    if a.was == 'ablauf': sys.exit(ablauf(a, plan))
    if a.was in ('rendern', 'alles') and not a.breite: a.breite = passende_breite(a.max_stunden)   # --breite 0 wählt selbst
    c = rendern(a, plan) if a.was in ('rendern', 'alles') else 0
    sys.exit(c or (schnitt(a, plan) if a.was in ('schnitt', 'alles') else 0))
