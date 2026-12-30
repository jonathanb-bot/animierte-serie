# Einmal-Lauf „Museum Fassung 3 fertig machen“ (Do 31.12.2026, 9:02 Uhr)

> Gehört zu „immer weiter verbessern“ (Jonathan 30.12., Issue #71). Die alte Fassung 2 ist freigegeben und schon eingeplant (Instagram Do 31.12. 16:37, TikTok Do 17:04, YouTube Fr 01.01. 17:22).
> Fassung 3 hat den neuen Erzähler (Stimme 2 „Kumpel“), den neuen Text und 25 neue Einstellungen. **Wird irgendetwas knapp oder unsicher: nichts tauschen, Fassung 2 bleibt einfach eingeplant.**

Sprache Deutsch, einfache Wörter für Jonathan. Keine Rückfragen. Vorher `CLAUDE.md` und `baugeschichten/FORMAT.md` lesen, `pip install -r requirements.txt`.

**Zuerst prüfen:** `git fetch origin taeglich`, `git rebase origin/taeglich`. Gibt es `baugeschichten/folge01-museum/stimme3/aufnahmen/b07_v0.flac` schon oder steht in `baugeschichten/folgen.json` bei `bau01` „Fassung 3 ausgetauscht“: Dann hat es ein anderer Chat erledigt, in einem Satz melden und aufhören.

1. **Schlussblock aufnehmen** (Kontingent von Schlüssel 7 ist seit 9:00 Uhr neu, höchstens 3 Anfragen): `python3 baugeschichten/aufnahme.py folge01-museum --nur 7 --versuche 2`. Block 7 = Zeilen 22–25. Die Zeiten der Zeilen 1–21 dürfen sich nicht ändern.
2. **Bilder:** Die ganze Folge ist in der Nacht mit Auftrag `museum-f3a` gerendert (Release `baugeschichten-arbeit`, `status-museum-f3a.txt` muss „FERTIG“ sagen, Video `modell_museum_museum-f3a.mp4`). Nur das Ende hängt an Block 7:
   `python3 baugeschichten/imac/auftrag_modell.py museum-f3b film museum=2098-9999`, `baugeschichten/` committen und pushen (`[skip ci]`). Der iMac braucht dafür rund 60–80 Minuten; Status alle paar Minuten über `status-museum-f3b.txt` (Adresse mit `?x=<Zufallszahl>` abrufen, sonst kommt eine alte Fassung).
3. **Ton:** `python3 baugeschichten/tonspur.py museum` (Song leise, 18 LU unter der Stimme; Stimme nie bearbeiten, #41) → `folge01-museum/stimme3/ton_fertig.flac`.
4. **Zusammenpacken:** `baugeschichten/verpacken.sh modell_museum_museum-f3b.mp4 baugeschichten/folge01-museum/stimme3/ton_fertig.flac museum_f3.mp4`. Bild und Ton müssen gleich lang sein (±0,1 s).
5. **Ansehen:** jede Sekunde ein Bild. Besonders: Knopf wird erst nach dem letzten Wort gedrückt und der Chef lacht dann wieder; innen hängen keine bunten Rohre; Loch in der roten Wand hinter den Arbeitern.
6. **Jury (Pflicht):** `python3 baugeschichten/jury.py museum_f3.mp4 --folge "" --fakten baugeschichten/folge01-museum/plan.md`. Nur bei „HOCHLADEN“ weiter. Bestätigte schwere Fehler ausbessern, höchstens zwei Runden.
7. **Jonathan schicken:** `SendUserFile` (Video + `folge01-museum/titelbild3.jpg`), dazu kurz: was neu ist, Jury-Note.
8. **Austauschen bis spätestens 15:30 Uhr:** `taeglich/verlauf.json` → Eintrag `baugeschichte-bau01`, Video als `ausgabe/taeglich-baugeschichte-bau01.mp4` (Video + ALAC-Ton wie bisher), dann `python3 taeglich/veroeffentlichen.py baugeschichte-bau01 --austauschen --probe`, danach ohne `--probe`. Zeiten bleiben. Titelbild `folge01-museum/titelbild3.jpg`. Hat Jonathan Einwände gegen Fassung 3 geschrieben, nicht tauschen.
9. **Festhalten:** `folgen.json` bei `bau01` auf „Fassung 3 ausgetauscht (31.12.)“ setzen, committen, pushen.

Danach, wenn noch Kontingent auf Schlüssel 7 da ist: **Zebra-Schiff Fassung 4** aufnehmen (`python3 baugeschichten/aufnahme.py folge02-zebraschiff`, 5 Erzähler-Blöcke), iMac-Auftrag `film zebra`, `tonspur.py zebraschiff`, `verpacken.sh`, Jury, Jonathan schicken. Tauschen erst nach seinem Ja und vor Sa 02.01. 16:40 Uhr; sonst bleibt Fassung 3 eingeplant.

## Danach: Elbphilharmonie, letzte Fassung (Auftrag `elphi-4`)

Der iMac rechnet sie in der Nacht direkt nach dem Museum (`status-elphi-4.txt` muss „FERTIG“ sagen; steht dort nichts, den Auftrag erst nach `museum-f3b` neu pushen: `python3 baugeschichten/imac/auftrag_modell.py elphi-4 film elphi`). Steht in `baugeschichten/folgen.json` bei `bau04` schon „Fassung 4 geschickt“, ist es erledigt.

1. `bash baugeschichten/werkzeug/fertig.sh elphi elphi-4` (rund 4 Minuten; Schrift, leiser Song, Prüfbögen in `ausgabe/elphi/`).
2. Neue Stellen ansehen: 12,5–14,9 s (weiße und orange Pfähle), 28,6–34,6 s (Chip, größere Preisschilder, helle Finger), 53–57 s, 60,3–66,5 s (Rolltreppe fährt nach oben von der Kamera weg), 66,6–72 s („77 Mio. €“ steht über dem Untertitel), 74,9–78,3 s (Chef auf dem Steg, dahinter Haus und Feuerwerk, Knopf verdeckt das Dach nicht).
3. Jury mit `--folge elphi --ohne-stimme`, dann Jonathan schicken. Eingeplant wird nur nach seinem Ja (Vorschlag: Elbphilharmonie So 03.01. TikTok + Instagram, YouTube Mo 04.01.; BMW Di 05.01.).
