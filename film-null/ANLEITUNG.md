# Bau-Anleitung „NULL – Der Fehler im System“, Folge 1

Gut zehnminütiger 3D-Film, komplett als Python-Code für Blender (`bpy`): Roblox-artige Figuren, Kinolicht, Anime-Tempo, trockener Humor.
`STORY.md` = Jonathans Geschichte (sein Wortlaut gilt) · `drehtext.py` = gültiger Text mit Nummern, Sprecher, Pausen · `REGIE.md` = Bildideen, Plätze, Anschlüsse · `szenen/k00.py` = Proben und vier fertige Schlüsselbilder (21–24) als Muster.
Für diesen Film gilt Jonathans eigener Text vor den Formatregeln in `CLAUDE.md`. Nichts posten, kein Pull Request, `film-schatten/` nicht anfassen. Nur kostenlose Werkzeuge.

## Ablauf
1. `bash hilfe/einrichten.sh` (einmal, ca. 1–2 min, Blender als Modul).
2. Lesen: dieses Blatt, `REGIE.md` (Allgemeines + eigene Szene), `szenen/werkzeug.py` ganz, `szenen/k00.py` ab `@szene(21)`, in `engine/welten.py` die Beschreibung der eigenen Kulisse. Rest nur bei Bedarf.
3. Alle eigenen Nummern in **eine** Datei `szenen/kXX.py` schreiben (k01 = 101–113, k02 = 201–223 …). Erst alles schreiben, dann Bilder ansehen.
4. Standbilder (im Hintergrund, höchstens 3 Gruppen gleichzeitig): `ZEIT=200 hilfe/bogen.sh <scratch>/a 480 5 4 101,102 103-105` → `<scratch>/a.jpg`. Mit `ANTEILE=.1,.5,.9` drei Bilder pro Einstellung (Verwandlungen, Werfen, Auftauchen).
5. Jedes Bild wirklich ansehen und verbessern, bis es sitzt (Prüfliste). Committen, pushen.
6. Sobald `ton/zeiten.json` da ist (`git pull`): Bewegungsprüfung `~/.film-schatten/bin/python film.py ablauf 101-113 --prozesse 3` → `raus/ablauf/101.jpg` … (4 Bilder pro Sekunde, rote Linie = Schnitt). Jeden Streifen ansehen, Fehler beheben. Vorher nicht, sonst muss sie doppelt gemacht werden.

`engine/`, `szenen/werkzeug.py`, `zeitplan.py`, `drehtext.py` benutzen alle Chats gleichzeitig: **nicht umbauen**, eigene Helfer gehören in die eigene Datei. Nur echte Fehler dort klein beheben und im Commit nennen.
Push nur auf `claude/film-null`, vorher `git pull --no-rebase --no-edit origin claude/film-null`, nie force. Keine Bilder, Videos, Modelle committen.

## Der Look
- Kräftige Farben, pro Ort eine klare Farbwelt (Stadt blutrot · Arena gold/blau · Schulhof hell · Zimmer violett/orange · Höhle blau → rot · Thronsaal violett/schwarz · Götter weiß/gold). Lichtkanten, Tiefe, Funken, Tiefenunschärfe in Nahaufnahmen.
- **Schnelle Schnitte**: im Mittel 1,8 s pro Einstellung, 2–4 Einstellungen pro längerer Zeile. Gespräche: Sprecher, Zuhörer, Totale wechseln. Jede Einstellung hat eine kleine ruhige Kamerabewegung, in Action große. Immer ein Wechsel zwischen groß und weit.
- **Kael macht alles klein**: ruhige Kamera, fast mittig, kaum Bewegung, `genervt` + `strich`. Je gewaltiger die Gefahr, desto gelangweilter er. Beim **Ablehnen** hört jede Bewegung im Bild schlagartig auf, der Effekt ist einfach weg (kein Zerplatzen), danach 1–2 s Stille mit winzigem Detail (fallender Chip, Staub).
- Ausnahmen, in denen er zum ersten Mal wach wirkt: 726, 805, 809–816.
- Text im Bild nur auf Systemfenstern, Schildern und den zwei Karten (113, 918). Keine Untertitel.

## Szene schreiben
```python
"""Szene 1: Eine zerstörte Welt."""
from szenen.werkzeug import *

@szene(105)
def s105(z):
    w = W.stadt(); k = kael(); ...                       # Kulisse, Figuren, Licht bauen (läuft einmal)
    a = z.s[1]                                           # Beginn des 2. Teilsatzes (an . ? ! : getrennt), z.s[0] = 0
    b = z.bei('telefoniere') - .1                        # Sekunde, in der ein Wort gesprochen wird
    # z.sprich = Ende der Stimme, z.d = Ende der Nummer. In stummen Nummern ist z.sprich = 0, dort Zeitpunkte als Anteil von z.d
    def pose(t):                                         # für jedes Bild, t = Sekunde in der Nummer
        lebe(k, t, **P['sitzt']); schau(k, ziel, .6); k.mimik(bl(k, t, 'genervt'), z.mund(t, ruhig=True))
    z.cam(0, ort, ziel, ort2, ziel2, linse=32)           # Einstellung ab 0, fährt von ort/ziel nach ort2/ziel2
    z.cam(a, ort, ziel, ort2, ziel2, linse=42, blende=.7)
    return pose
```
Gleicher Aufbau für mehrere Nummern: eine Funktion `def hof(z): …` in der eigenen Datei, die ein dict zurückgibt.
`z.cam(ab, ort, ziel, ort2=None, ziel2=None, linse=32, linse2=None, rolle=0., rolle2=None, w=1.0, blende=None, kurve='sanft'|'lin'|'weich'|'raus'|'rein', bahn=None, schnell=False, fokus=None)`: `blende` = Tiefenunschärfe (Gesichter .5–1.5), `bahn=lambda x, t: (ort, ziel, rolle)` (x 0→1), fertig: `bogen(...)` (Kreisfahrt), `erschuettert(o1, z1, o2, z2, a, st)` (Wackeln ab a). `schnell=True` nur für sehr schnelle Bewegung (Bewegungsunschärfe, kostet Zeit).
`z.nachher = lambda t: dict(blitz=0..1, schwarz=0..1, toenung=((r, g, b), stärke), saettigung=…, kontrast=…, gluehen=…)` bearbeitet das fertige Bild (weißer Blitz, Schwarz, Farbstich).
**Alles wird allein aus `t` berechnet** (Bilder werden einzeln und in beliebiger Reihenfolge gerendert). `random.Random(saat)` nur beim Aufbau. Nie feste Sekunden, wenn ein Wort den Takt gibt: `z.bei`, `z.s`, `z.sprich`.

### Figuren (Blick nach −Y bei `drehung=0`, nach +Y bei `pi`, θ schaut nach (sinθ, −cosθ))
`kael(kapuze=False)`, `leon()`, `mira()`, `finn()`, `lehrer(klemmbrett=True)`, `freund(0|1)`, `retter(i)`, `schueler(name, i)`, `kaempfer(name, i)`. Kapuze im Lauf wechseln: `k.kapuze(True|False)`.
`Malzar()` (4 m = 14 Einheiten, gleiche Gelenke, `m.mimik(augen=Glut, maul=0..1)`, `m.krone_bruch(u)`, `m.umhang` läuft über `lebe`), `Monster(4.5)` (50 hoch, `m.pose(t, kopf, maul, augen, blinzel, rumpf, armR, armL, ellR, ellL, huefte, ort, drehung)`, `m.maulort()`, `m.glut(x)`), `Kleinmonster(art 0–3)` (`.pose(t, huepf, ort=, drehung=)`, `.eis(True)`), `Gott(nr 0–10)` (`.augen(x)`).
Maße im Stand: Gesichtsmitte z 4,66, Schultern 3,72, Scheitel ca. 5,6, Armreichweite 1,95; sitzend Gesicht 3,71 über dem Ort, `kniet` 3,68, `boden` 3,11. Bei kleinen/großen Figuren mal `wurzel.scale` (Finn .80, Mira .95, Malzar 2,5). Seite `'R'` liegt bei lokal −X.
`grund(f, ort=, drehung=, **P['sitzt'])` setzt die Grundhaltung. In `pose` zuerst `lebe(f, t, wind=0..1, **P['locker'])`, dann `greif(f, 'R', punkt, x=1)`, `schau(f, ziel, x)`, `f.mimik(augen, mund)`, `f.hand('R', 'faust'|'offen'|'zeige'|'zwei')`.
Haltungen `P`: locker taschen verschraenkt stolz zeigt jubel zuckt laden handy kampf wirft sitzt kniet boden liegt. Gehen: `lebe(k, t, **k.gehen(t))` (Standardtempo passt zu ca. 8 Einheiten pro Sekunde; `k.gehen(t, 1.1, .45)` schlendert mit ca. 4).
Liegende Figur: `f.wurzel.rotation_euler = (-pi/2, 0, w)` mit `ort` z ≈ .6.
Augen: offen zu froh genervt wuetend schock sterne kneif muede braue (hebt eine Augenbraue) weit angst links rechts ernst leer. Münder: strich o laecheln traurig welle grins schrei schief a e zaehne smirk kau kau2 schmoll klein.
**Sprechen**: `z.mund(t)` folgt der echten Stimme (`zu='smirk'` = Mund in Pausen, `laut_=True` für Schreien, `ruhig=True` für Kael). Malzar: `m.mimik(1, z.laut(t))`, Monster: `maul=.1 + .7 * z.laut(t)`. Nur der Sprecher der Nummer bewegt den Mund, Erzähler und System nie. Kauen: `'kau' if int(t * 5) % 2 else 'kau2'`.
`bl(f, t, 'genervt')` = blinzeln. `kopfort(f)`, `handort(f, 'R')`, `rel(ort, dreh, x, y, z)` = Punkt im Raum einer Figur (y negativ = vor ihr), ideal für Kameras: `z.cam(a, rel(O, d, .9, -5, 4.9), rel(O, d, 0, 0, 4.6), rel(O, d, .7, -4.2, 4.85), rel(O, d, 0, 0, 4.62), linse=42, blende=1)`.
`Tropfen(f).pose(x)`, `Traenen(f).pose(t, an)`, `wandel(f, 'klar'|'weiss'|'staub') -> setze(x)` (Malzars Auflösung: `'staub'`; erst aufrufen, wenn die Figur fertig ist).

### Requisiten
`chipstuete(eltern, ort, gr)`, `chip(...)`, `handy(eltern, ort, dreh, gr, bild='spiel'|'anruf'|'kein_netz')` → (Objekt, Licht), `am_ohr(f, hy)`, `sandwich()`, `rucksack(eltern, ort, farbe)`, `dose`, `wanduhr`, `auto`, `sitzbank`, `splitter_krone()`, `Kette(punkte|funktion, r, d, m)` mit `.pose(punkte, x)`, `halte(f, 'R', objekt, ort, dreh)` (an den Unterarm), `kopfkind`.
`ks = Koenigsschwert()`; `schwert_zu(ks, m, ziel)` in `pose` legt es in Malzars Faust, Klinge zeigt auf `ziel` (Länge ab Faust ca. 15); `ks.bruch(u)` zerspringt. `eiszapfen(name, lang, r)`, `eismat()`.

### System, Effekte, Kulissen
`f = Fenster(zeilen, stil='blau'|'gold'|'rot'|'schwarz'|'lila', b=Breite, kopf='STATUS', splitter=True)`; Zeilen: Text, `(Text, Größe, 'l'|'m'|'titel')` oder `paare(STATUS_FALSCH)` („NAME|KAEL“); `f.wurzel.location/.rotation_euler/.scale`; `f.pose(t, auf, tippen, zu, bruch, tempo, flackern, schwer)`. Vorderseite −Y, es leuchtet die Figur davor an. Fertige Listen: `STATUS_FALSCH, STATUS_WAHR, STATUS_MALZAR`. Immer so nah zeigen, dass man die Schrift auf dem Handy lesen kann, und lange genug (ca. 0,45 s pro Zeile).
`Risse(ort, gr, dreh=…)` `.pose(x)`, `karte(text, gr)` (große Schrift), `E.Energiestrahl(a, b, r).pose(t, laenge, dicke)`, `E.energiekugel(name, kern, saum, r=, licht_st=, dunkel=)` → (Leerobjekt, setze(x)), `E.Teilchen(ort, n, zeit, kraft, 'funken'|'brocken', …).pose(t)`, `E.druckring(ort, zeit, r1)(t)`, `E.feuer([(x, y, z, Höhe)…])`, `E.Rauch([(x, y, z, Größe)…]).pose(kameraort, dichte, wachsen, heben)`, `E.Portal(ort, r, farbe).pose(t, x)`, `E.tempostriche`, `W.Glut(mitte, groesse).pose(t)`, `K.staub`, `K.strahl`, `wackel(t, a, st)`.
Kulissen (Plätze und Regler stehen in den Beschreibungen): `W.stadt()`, `W.arena()`, `W.lichtsaeule()`, `W.schulhof()`, `W.zimmer()`, `W.portalplatz()`, `W.hoehle()`, `W.thronsaal()`, `W.steintor()`, `W.himmelsraum()`, `W.himmel(art)`. Mengen: `Publikum(plaetze, haltungen, anzahl, saat, art='schueler'|'kaempfer', liegen=True)`, `.pose(t, huepf)`.
Licht: `licht('AREA'|'POINT'|'SPOT'|'SUN', ort, stärke, farbe, größe, ziel=)`, `licht3(ziel, st, dreh, abstand=8)` = Führungs-, Kanten-, Fülllicht für eine Figur mit Blickrichtung `dreh`, `spot(...)`. Leuchtmaterial (`leuchtmat`, `leuchtregler`) bleibt nur bis etwa Stärke 2 farbig, darüber wird es weiß.
Mehrere Orte in einer Nummer: `with Ort((400, 0, 0)): …`. Wer in einer Einstellung stört, steht in `pose` auf z = −90.

## Prüfliste für jedes Bild
- Das Wichtige ist sofort zu erkennen. Gesicht nie verdeckt (Hände, Schwerter, andere Figuren, Kapuze) und nicht abgeschnitten. Meldung `VERDECKT?` immer ansehen.
- Nichts steckt ineinander, nichts schwebt ungewollt, Füße auf dem Boden, Hände greifen wirklich.
- Helle Haut und Leons weiße Uniform nicht ausgebrannt, Gesichter heller als der Hintergrund oder klar als Silhouette. Im Thronsaal und in der Höhle braucht jede Figur eigenes Licht.
- Haare, Kapuze und Kragen aus jedem gezeigten Winkel sauber.
- Anschluss zur Nummer davor und danach (Platz, Licht, Kapuze, Rucksack, Zustand, siehe `REGIE.md`).
- Mengen sichtbar im Bild, Hintergrundfiguren reagieren.
- Aufbau unter ca. 20 s, ein Bild 480 × 270 mit 5 Proben unter ca. 6 s, sonst vereinfachen.
Bewegung (Ablauf-Streifen): keine Sprünge, Füße rutschen nicht, Kamera fährt durch nichts hindurch, Aktion genau auf ihrem Wort, mindestens 0,5 s zu sehen, große Posen holen kurz aus und federn nach.
