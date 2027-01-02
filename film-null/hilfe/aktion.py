"""Rendert den Anteil einer von mehreren Maschinen (GitHub Actions). Auftrag in hilfe/actions.json.
python hilfe/aktion.py plan        Liste der Anteile für die Matrix (je ca. "stueck" Bilder)
python hilfe/aktion.py 3 16        Anteil 3 von 16: immer 10 Bilder am Stück, so bekommt jede Maschine gleich viel von schweren und leichten Sätzen.
Nach 320 Minuten hört eine Maschine auf und liefert, was sie hat."""
import json, os, sys, time
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H)
import film
from zeitplan import zeitplan
a = json.load(open(os.path.join(H, 'hilfe', 'actions.json'))); w = set(film.nummern(a['saetze'])); plan = [e for e in zeitplan() if e['nr'] in w]; gesamt = sum(e['bilder'] for e in plan)
if sys.argv[1] == 'plan': n = max(1, min(250, round(gesamt / a.get('stueck', 110)))); print('teile=' + json.dumps(list(range(n)))); print('anzahl=%d' % n); print('ganz=%s' % ('true' if len(plan) == len(zeitplan()) else 'false')); sys.exit()
i, n = int(sys.argv[1]), int(sys.argv[2]); regie = film.szenen_laden(); k = 0; schlecht = []; t0 = time.time(); zahl = 0
for e in plan:
    nur = [f for f in range(e['bilder']) if (k + f) // 10 % n == i]; k += e['bilder']
    while nur:
        if time.time() - t0 > 320 * 60: print('Zeitgrenze, der Rest bleibt offen', flush=True); sys.exit(2)      # rot, damit der Teil neu gestartet werden kann
        st, nur = nur[:10], nur[10:]
        for versuch in range(3):      # ein Aussetzer kostet nicht den ganzen Block
            try: zahl += regie.satz_rendern(e, film.STANDARD, a['breite'], a['proben'], 'CPU', a['wisch'], nur=set(st)); print('Satz %d: %d Bilder, zusammen %d in %.0f min' % (e['nr'], len(st), zahl, (time.time() - t0) / 60), flush=True); break
            except Exception: import traceback; print('FEHLER', e['nr'], 'Versuch', versuch + 1, traceback.format_exc()[-900:], flush=True)
        else: schlecht.append(e['nr'])
sys.exit(1 if schlecht else 0)
