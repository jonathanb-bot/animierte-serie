"""Rendert den Anteil einer von mehreren Maschinen (GitHub Actions): python hilfe/aktion.py 3 16   (Auftrag in hilfe/actions.json)
Immer 10 Bilder am Stück gehören einer Maschine, so bekommt jede gleich viel von schweren und leichten Sätzen."""
import json, os, sys, time
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import film
from zeitplan import zeitplan
i, n = int(sys.argv[1]), int(sys.argv[2]); a = json.load(open(os.path.join(H, 'hilfe', 'actions.json'))); regie = film.szenen_laden(); w = set(film.nummern(a['saetze'])); k = 0; schlecht = []; t0 = time.time(); zahl = 0
for e in zeitplan():
    if e['nr'] not in w: continue
    nur = {f for f in range(e['bilder']) if (k + f) // 10 % n == i}; k += e['bilder']
    if not nur: continue
    try: zahl += regie.satz_rendern(e, film.STANDARD, a['breite'], a['proben'], 'CPU', a['wisch'], nur=nur); print('Satz %d: %d Bilder, zusammen %d in %.0f min' % (e['nr'], len(nur), zahl, (time.time() - t0) / 60), flush=True)
    except Exception: import traceback; schlecht.append(e['nr']); print('FEHLER', e['nr'], traceback.format_exc()[-900:], flush=True)
sys.exit(1 if schlecht else 0)
