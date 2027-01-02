"""Rendert den Anteil einer von mehreren Maschinen (GitHub Actions). Auftrag in hilfe/actions.json.
python hilfe/aktion.py plan        Liste der Anteile für die Matrix (je ca. "stueck" Bilder)
python hilfe/aktion.py 3 16        Anteil 3 von 16: immer 10 Bilder am Stück, so bekommt jede Maschine gleich viel von schweren und leichten Sätzen.
Nach 320 Minuten hört eine Maschine auf und liefert, was sie hat."""
import json, os, sys, time
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import film
from zeitplan import zeitplan
a = json.load(open(os.path.join(H, 'hilfe', 'actions.json'))); w = set(film.nummern(a['saetze'])); plan = [e for e in zeitplan() if e['nr'] in w]; einzeln = a.get('bilder')   # {"20": [13, 14]} rendert nur diese Bilder
gesamt = sum(map(len, einzeln.values())) if einzeln else sum(e['bilder'] for e in plan)
if sys.argv[1] == 'plan': n = max(1, min(250, round(gesamt / a.get('stueck', 110)))); print('teile=' + json.dumps(list(range(n)))); print('anzahl=%d' % n); sys.exit()
i, n = int(sys.argv[1]), int(sys.argv[2]); regie = film.szenen_laden(); k = 0; schlecht = []; t0 = time.time(); zahl = 0
for e in plan:
    nur = [f for f in range(e['bilder']) if (k + f) // 10 % n == i]; k += e['bilder']
    if einzeln: alle = [(s, f) for s in sorted(einzeln, key=int) for f in einzeln[s]]; nur = [f for s, f in alle[len(alle) * i // n:len(alle) * (i + 1) // n] if int(s) == e['nr']]
    while nur:
        if time.time() - t0 > 320 * 60: print('Zeitgrenze, der Rest bleibt offen', flush=True); sys.exit(0)
        st, nur = nur[:10], nur[10:]
        try: zahl += regie.satz_rendern(e, film.STANDARD, a['breite'], a['proben'], 'CPU', a['wisch'], nur=set(st)); print('Satz %d: %d Bilder, zusammen %d in %.0f min' % (e['nr'], len(st), zahl, (time.time() - t0) / 60), flush=True)
        except Exception: import traceback; schlecht.append(e['nr']); print('FEHLER', e['nr'], traceback.format_exc()[-900:], flush=True); break
sys.exit(1 if schlecht else 0)
