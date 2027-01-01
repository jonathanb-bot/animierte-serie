# Bau-Anleitung „Ich habe KEINEN Schatten“

Zehnminütiger 3D-Film im Look der Vorlage (siehe `ANALYSE.md`), komplett als Python-Code für Blender (`bpy`).
Geschichte und Bildideen: `STORY.md`. Gültiger Sprechtext: `drehtext.py` (`T[nr] = (Text, Pause)`). Regieplan für die offenen Sätze: `REGIE.md`.
Für diesen Film gelten die Inhalts- und Formatregeln aus `CLAUDE.md`/den Issues **nicht** (Jonathan: „Ohne den regeln im repo“). Nichts posten, nichts auf anderen Branches anfassen.

## Ablauf

1. `bash hilfe/einrichten.sh` (einmal, lädt Blender als Modul, ca. 1–2 min).
2. Zwei fertige Kapitel als Muster lesen: `szenen/k05.py` und `szenen/k07.py`, dazu `szenen/werkzeug.py` ganz. Die Engine nur bei Bedarf gezielt nachschlagen.
3. Alle eigenen Sätze in **eine** Datei `szenen/kXX.py` schreiben (Name steht im Auftrag). Erst alles schreiben, dann Bilder.
4. Standbilder im Hintergrund rendern (`run_in_background`), höchstens 3 Gruppen gleichzeitig, 1–2 Sätze pro Gruppe:
   `ZEIT=200 hilfe/bogen.sh <scratch>/a 480 5 4 96,97 98,99 100`  →  `<scratch>/a.jpg` ansehen.
   Mit `ANTEILE=.1,.5,.9` gibt es drei Bilder pro Einstellung (für Verwandlungen, Auftauchen, Licht an/aus).
5. Jedes Bild wirklich ansehen und verbessern, bis es sitzt (Prüfliste unten). Dann committen und pushen.

`engine/` und `szenen/werkzeug.py` werden von allen Chats gleichzeitig benutzt: **nicht umbauen**. Eigene Helfer gehören in die eigene Kapiteldatei. Nur ein echter Fehler darf dort klein behoben werden (im Abschlussbericht nennen).
Push: nur auf `claude/dreamy-euler-wfn7hg`. Hat jemand anderes inzwischen gepusht: `git pull --no-rebase --no-edit origin claude/dreamy-euler-wfn7hg`, dann erneut pushen. Keine Bilder, Videos oder Modelle committen.

## Der Look (wie die Vorlage)

- Roblox-Figuren in weichem Kinolicht, kräftige Farben, Messing, Blaugrün und Dunkelblau gegen warmes Laternenlicht, Lichtstrahlen, Dunst, Tiefenunschärfe in Nahaufnahmen.
- **Kein Text im Bild** außer auf Gegenständen (Plakat, Schild). Keine Untertitel, keine Anzeigen.
- Schnelle Schnitte: im Schnitt 1,8 s pro Einstellung, 2–4 Einstellungen pro Satz. Jede Einstellung hat eine ruhige, kleine Kamerabewegung. Wechsel zwischen groß (Gesicht, Hände) und weit.
- Trockener Humor über Gesichter: `genervt`, `strich`, plötzliches `schock`. Der Erzähler (Nilo) bewegt den Mund nur bei wörtlicher Rede, die im Satz in „…“ steht.
- Nilo und Frau Sonntag werfen **nie** einen Schatten (die Helfer erledigen das).
- **Keine Sterne am Himmel über Kap Lumen vor Satz 121** (die Stadt hatte drei Jahre keine Nacht). Außen vorher `D.himmel('hell')`, `'sturm'` oder `'schwarz'`. Sterne gibt es vorher nur in Nilos Nacht.

## Szene schreiben

```python
"""Kapitel 8: Das Licht."""
from szenen.werkzeug import *

@szene(96)
def s96(z):
    a = z.s[1]                      # Beginn des 2. Teilsatzes (getrennt an . ? ! :)   z.s[0] = 0
    b = z.bei('Glühwürmchen') - .1  # Sekunde, in der ein Wort gesprochen wird
    # z.sprich = Ende der Stimme, z.d = Ende des Satzes (mit Pause)
    ... Kulisse, Figuren, Licht bauen ...
    def pose(t):                    # wird für jedes Bild aufgerufen, t = Sekunde im Satz
        lebe(n, t, **P['locker']); schau(n, (0, 36, 17), .9); n.mimik(bl(n, t), 'strich')
    z.cam(0, ort, ziel, ort2, ziel2, linse=32)            # Einstellung 1, fährt von ort/ziel nach ort2/ziel2
    z.cam(a, ort, ziel, ort2, ziel2, linse=40, blende=.7)  # Schnitt bei a
    return pose
```

`z.cam(ab, ort, ziel, ort2=None, ziel2=None, linse=32, linse2=None, rolle=0., rolle2=None, w=1.0, blende=None, kurve='sanft'|'lin'|'weich'|'raus'|'rein', bahn=None, schnell=False, fokus=None)`.
`blende` = Tiefenunschärfe (klein = mehr, Gesichter .5–.9), `bahn=lambda x, t: (ort, ziel, rolle)` ersetzt die gerade Fahrt (x läuft 0→1), `schnell=True` nur für sehr schnelle Bewegung (Bewegungsunschärfe), `fokus` = Punkt für die Schärfe.
Alles, was sich bewegt, muss allein aus `t` berechnet werden (Bilder werden einzeln und in beliebiger Reihenfolge gerendert). Kein Zufall in `pose`, `random.Random(saat)` nur beim Aufbau. `t` darf nie von vorher abhängen.

### Grundbausteine (`engine/basis.py`, in `werkzeug` enthalten)
`mat(name, farbe, rau, metall, leucht, leuchtfarbe, korn, korngroesse, lack, samt, haut, fleck)`, `leuchtmat(name, farbe, st, deckung=1)`, `leuchtregler(name, farbe, st) -> (m, setze)`; gleiche Namen teilen sich das Material.
`kasten(name, groesse, rund, mats=[..], ort=, dreh=, eltern=)`, `walze(name, r, h, r2=, n=, achse=)`, `kugel(name, r, skal=, n=)`, `ring(name, r, dicke)` (liegt in der XZ-Ebene), `flaeche(name, punkte, tiefe)` (XZ-Ebene), `rohr(name, punkte, dicke)`, `schrift(text, gr, font, tiefe)`, `leer(name, eltern, ort)`.
`licht(art, ort, st, farbe, groesse, ziel=, kegel=, eltern=)` mit `'AREA' 'POINT' 'SPOT' 'SUN'`; `licht3(ziel, st, dreh, abstand=8)` = Führungs-, Füll- und Kantenlicht für eine Figur mit Blickrichtung `dreh`.
Zeitkurven: `weich(t, a, b)` 0→1, `raus(t, a, b)` schnell los, `feder(t, a)`, `misch(a, b, x)`, `zu(von, nach)` = Drehung, damit eine Figur dorthin schaut. `DUNST.update(dichte=…)`, `welt(x)` = Himmelshelligkeit relativ.

### Figuren
Blick nach −Y bei `drehung=0`, nach +Y bei `pi`; θ schaut nach (sinθ, −cosθ). Gesichtsmitte z = 4,66 im Stand, 3,11 bei `boden`, 3,68 `kniet`, 3,71 `sitzt`; Schultern z 3,72; Armreichweite ca. 1,95. Von der Figur aus ist Seite `'R'` bei lokal −X, `'L'` bei +X.
`n = nilo(laterne=True)`, `pia()`, `konrad()`, `sonntag()`, `ida()`, `klein()` (kleiner Nilo), `lehrer()`, oder frei `Figur(name, rang, haut=, haar=('bob'|'wuschel'|'stachel'|'lang'|'zopf'|'dutt', farbe), saat=, mantel=(farbe, paspel, futter))`; kleiner machen mit `f.wurzel.scale`.
`grund(f, ort=, drehung=, **P['sitzt'])` setzt die Grundhaltung, in `pose` immer zuerst `lebe(f, t, wind=0.., **P['locker'])` (Atmen, Stoff, Haare), danach `greif(f, 'R', punkt, x=1)`, `schau(f, ziel, x)`, `f.mimik(augen, mund)`, `f.hand_offen('R', True)`.
Haltungen `P`: locker verschraenkt stolz zeigt jubel zuckt laden sitzt kniet boden. Gehen: `lebe(n, t, **n.gehen(t))` (Standardtempo passt zu ca. 8 Einheiten pro Sekunde, sonst rutschen die Füße).
Augen: offen zu froh genervt wuetend schock sterne kneif. Münder: strich o laecheln traurig welle grins schrei schief. Sprechen: `f.mimik(bl(f, t), spr(f, t, von, bis, 'strich', 'o'))`.
`kopfort(f)`, `handort(f, 'R')`, `rel(ort, dreh, x, y, z)` = Punkt im Raum einer Figur (y negativ = vor ihr): ideal für Kameras, z. B. Gesicht `z.cam(a, rel(O, d, .7, -4.6, 4.9), rel(O, d, 0, 0, 4.55), rel(O, d, .5, -3.8, 4.85), rel(O, d, 0, 0, 4.6), linse=40, blende=.6)`.
`Traenen(f).pose(t, an)`, `Tropfen(f).pose(x)`, `nachtfigur(f)` (Haut wie Sternenhimmel, leuchtende Augen), `wandel(f, 'nacht'|'klar'|'weiss') -> setze(x)` (stufenlos in Sternenhimmel / durchsichtig / im Licht verblassend; erst aufrufen, wenn die Figur fertig gebaut ist), `Nachtwolke(n).pose(t, ort, menge, weite, gr, richtung)`.

### Tiere (`engine/tier.py`)
`Wolf()`, `Tier('wolf'|'baer'|'fuchs'|'katze'|'hirsch'|'pferd', gr, saat)`: `steh(t, maul, kopf, wedeln, hals) geh(t, tempo) galopp(t) sprung(x, maul) sitz(x, t) lieg(x, t) verbeug(x, t) blinzel(zu) augenmat(m) zunge_raus`, `.wurzel.location/.rotation_euler/.scale`. Wolf bei Größe 1: Schulter 5, Kopf ca. 7,5 hoch, 11 lang.
`Maus(.62).pose(t, winken, zittern, kopf)`, `.lauf(t)`; `Kraehe(gr).flieg(t)`, `Gluehwurm(gr, licht_st).pose(t, hell) -> Schwebeversatz`, `Flachtier(art, gr)` (Scherenschnitt: hirsch wal drache hase fuchs eule krake …), `Biest(2.4)` mit `.leben(t, fl)` zusätzlich zu den Tier-Haltungen, `.viele` = Augenliste.

### Effekte (`E`) und Kulissen (`K`, `O`, `D`)
`E.Teilchen(ort, n, zeit, kraft, 'funken'|'brocken', farbe, st, groesse, richtung, streu, schwer, saat, mats, dauer).pose(t)`, `E.druckring(ort, zeit, r1, dauer, farbe, st)(t)`, `E.tempostriche`, `E.nachthaut()`, `E.idas_zeichen(t, t0, takt=.34)` → 1/0 (dreimal kurz, einmal lang), `K.strahl(name, von, nach, b0, b1, farbe, st)`, `K.staub(mitte, groesse, n, r, farbe, st, saat)`, `wackel(t, a)`.
Kulissen (Maße in den Docstrings): `K.flur()`, `O.speisesaal(nacht, lebendig)`, `O.gang(laenge)`, `O.besenkammer()`, `O.kinderzimmer()`, `O.halle()`, `D.kueste(zeit)`, `D.theater(zeit)`, `D.galerie(zeit, hell)`, `D.hof()`, `D.daecher(zeit)`, `D.festmeile(zeit)`, `D.kino()`, `D.wiese()`, `D.hauswand()`, `D.strassenband(zeit)`.
Kino: Leinwand y = −34,5 (30 breit, Mitte z 13), 8 Sesselreihen y = −16 + r·5,6, Höhe r·1,15 (r = 0…7), Projektor (0, 36, 17) Radius 6,2. Fertig gefüllt: `from szenen.k07 import kino_voll, oben_am_projektor, im_sessel, PLATZ_PIA, PLATZ_KON`; `k = kino_voll(strahlen=…, tiere=…)`, in `pose` `k['pose'](t)`; `s, so = oben_am_projektor(k, x)` stellt Frau Sonntag auf den Steg (Boden z 9,95, y 30,4, Geländer y 28).
Requisiten: `GrosseLaterne(ort, gr, oel=, licht_st=)` (`.offen(x) .setze_oel(x) .glut(x, t)`, Höhe 2,2), `streichholz`, `schachtel`, `eimer`, `zettel`, `plakat`, `bett`, `tisch`, `uhr`, `hebel`, `handrad`, `foto`, `besen`, `bus`, `klemmbrett`.
Mehrere Schauplätze in einem Satz: `with Ort((400, 0, 0)): …` baut versetzt. `himmel` und `DUNST` gelten für die ganze Szene. Wer in einer Einstellung stört, wird in `pose` auf z = −90 gestellt.

## Prüfliste für jedes Bild

- Das Wichtige ist sofort zu erkennen, Kopf nicht abgeschnitten, niemand verdeckt das Gesicht, um das es geht. Meldung `VERDECKT?` immer ansehen (Kamera steckt oft in einer Figur oder Wand).
- Nichts steckt ineinander (Hände in Gesichtern, Figuren in Möbeln, zwei Figuren am selben Platz), nichts schwebt.
- Nicht überbelichtet (Haut darf nicht weiß ausbrennen) und nicht schwarz; Gesicht heller als der Hintergrund oder klar als Silhouette.
- Laterne, Abzeichen, Ärmel und Frisur stimmen mit den anderen Kapiteln überein.
- Anschluss zum Satz davor und danach (Ort, Licht, Zustand der Figuren).
- Aufbau einer Szene unter ca. 20 s, sonst vereinfachen.

## Bewegungsprüfung (zweiter Durchgang)

Standbilder zeigen keine Bewegungsfehler. Deshalb jeden Satz als Bildstreifen ansehen (4 Bilder pro Sekunde, rote Linie = Schnitt, darunter Zeit, Einstellung und gesprochenes Wort):

`FILM=~/.film-schatten/bin/python; cd film-schatten; $FILM film.py ablauf 64-67 --prozesse 3`  →  `raus/ablauf/064.jpg` … (ca. 10–25 s pro Satz, im Hintergrund starten, Streifen einzeln ansehen). Genauer hinsehen: `--takt 2 --breite 480`.

Worauf achten:
- Springt etwas (Figur, Hand, Kopf, Licht, Kamera), ohne dass es gewollt ist? Ruckt eine Hand beim Loslassen zurück? Rutschen Füße beim Gehen?
- Steckt unterwegs etwas ineinander, fährt die Kamera durch eine Figur, Wand oder Säule, verdeckt etwas kurz das Gesicht?
- Passiert in jeder Einstellung etwas, oder steht das Bild tot? Kleine Bewegung (Atmen, Wind, Blick, Staub, Kamerafahrt) gehört immer dazu. Große Posen brauchen Schwung: kurz ausholen, schnell hin, leicht nachfedern.
- Kommt die wichtige Aktion genau auf ihr Wort? Ist sie lange genug zu sehen (mindestens ca. 0,5 s vor dem nächsten Schnitt)? Keine Einstellung unter ca. 0,7 s, außer bei gewollten Schnellschnitten.
- Wechselt das Bild oft genug? Im Mittel ca. 1,8 s pro Einstellung. Einstellungen über 3,5 s brauchen eine deutliche Kamerabewegung oder einen Schnitt dazwischen.
- Passt der Mund zur wörtlichen Rede, blinzeln die Figuren ab und zu?
- Ist es hübsch? Wenn eine Einstellung schwach, leer oder unklar wirkt, lieber neu stellen.
