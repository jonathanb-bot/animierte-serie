# Lauf „Baugeschichten – immer besser“ (Mo, Mi, Fr 13:12, neuer Chat)

> **Auftrag Jonathan 30.12. (Issue #71):** „Einplanen und immer weiter verbessern mit den viralsten Videos in dem Stil, von Sprechweise, Erzähler, dann verbessern und immer so weiter als laufende Aufgabe“ – dazu „der Erzähler soll sehr gut sein“, „2 Stimme am besten, aber für andere Personen jeweils andere Stimmen“ und „am Ende der Videos eine automatische Jury, die nach dem Fertigstellen alles genau kritisch hinterfragt“.

Zuerst lesen: `CLAUDE.md`, offene Issues mit Label `dringlich` und #69/#71, `baugeschichten/FORMAT.md`, `baugeschichten/sprechweise.md`, `baugeschichten/vorbilder.md`, `baugeschichten/themen.md`, `baugeschichten/folgen.json`. Sprache: Deutsch, einfache Wörter für Jonathan. Keine Rückfragen; wenn etwas Jonathans Entscheidung braucht, eine sinnvolle Voreinstellung nehmen, es im Abschlussbericht nennen und weiterarbeiten.

**Zuerst prüfen:** Steht in `baugeschichten/runde.json` ein `gesperrt_bis`, das heute oder später ist, oder ist der letzte iMac-Auftrag noch nicht „FERTIG“ (Release `baugeschichten-arbeit`, `status-<id>.txt` zur `id` in `baugeschichten/imac/auftrag.json`): nichts anfassen, das in einem Satz melden und aufhören.

## Der Kreislauf (jeder Lauf nimmt den nächsten offenen Schritt; steht in `baugeschichten/runde.json`)

1. **Zahlen** (nur wenn ein Video älter als 72 h ist): Aufrufe, Haltedauer, Abbruchstelle, Follows je 1.000 Aufrufe holen (Skill `serien-analytics`, Zernio), in `folgen.json` → `zahlen` eintragen. Eine Lehre in einem Satz nach `sprechweise.md` → „Runden“.
2. **Vorbilder**: die viralsten Videos im Stil der letzten 30 Tage suchen (BuiltByPorter, Architecture Timmy, SlowMo Med, MILIAN, @stherline350, neue mit über 1 Mio. Aufrufen; WebSearch, yt-dlp). Zwei bis drei laden, ansehen (Skill `watch`), Sprechweise messen (Wörter/min, Pausen, Satzlänge, Melodie) und Machart notieren: Einstieg, Tempo, Bildideen, Witz, Schluss. Nur Machart übernehmen, nie Figuren, Szenen oder Handlung (#42). Keine vidIQ-Credits.
3. **Eine Verbesserung wählen** (Haupt-Experiment der Runde, genau eine), in `sprechweise.md` oder `FORMAT.md` eintragen.
4. **Nächste Folge bauen**: Thema aus `themen.md` (Fakten mit Quelle prüfen, `plan.md`), Text nach `sprechweise.md` Abschnitt 3, Machart abwechseln: Figuren-Geschichte (`buehne.py`) · Modellvideo (`modellwelt.py`, Muster `film_bmw.py`, `film_elphi.py`). Erzähler Stimme 2 „Kumpel“ (Schlüssel 7, ab 9:00 Uhr neues Kontingent), jede andere Person eigene Stimme. Aufnehmen, auswählen, zusammensetzen und Wortzeiten in einem Schritt: `sprecher.json` im Folgen-Ordner anlegen (Muster `folge01-museum/sprecher.json`), dann `python3 baugeschichten/aufnahme.py <folgen-ordner>`. Ist das Tageskontingent leer, schätzt das Werkzeug die fehlenden Zeiten; das Bild kann schon rendern, nach 9:00 Uhr noch einmal aufrufen und nur die geänderten Einstellungen neu rendern.
5. **Rendern auf dem iMac**: Probebilder (`baugeschichten/imac/auftrag_modell.py <id> probe …`), ansehen, ausbessern, dann ganz. Status: Release `baugeschichten-arbeit`, `status-<id>.txt`. Ist der iMac aus: Lauf beenden und im Bericht sagen, dass er an sein muss (nichts in der Cloud rendern, das dauert Stunden).
6. **Fertigstellen**: Schrift und Musik (`schrift.py`, `tonspur.py`), Song leise (#70).
7. **Jury** (Pflicht): `python3 baugeschichten/jury.py <video> --folge <name> --vorbild <vorbild.mp4>`. Bestätigte Stellen selbst in groß ansehen, ausbessern, Jury noch einmal; höchstens drei Runden. Erst bei „HOCHLADEN“ weiter.
8. **Schicken**: Video in den Chat (`SendUserFile`), kurz dazu: Thema, was neu ist, Jury-Note. **Nicht selbst einplanen**, bis Jonathan Ja sagt oder „ab jetzt automatisch einplanen“ schreibt. Danach `taeglich/veroeffentlichen.py` (Uhrzeiten wie Folge 1 und 2: Instagram gegen 16:30, TikTok gegen 17:15, YouTube gegen 17:30, nie mehr als 2 Videos am Tag je Plattform, #39).
9. **Nachbessern**: Eine noch nicht veröffentlichte Folge, die klar schwächer ist als die neue Machart, darf überarbeitet werden. Erst Jonathan schicken, dann mit `--austauschen` ersetzen; ohne Antwort bleibt die freigegebene Fassung.

## Grenzen

- Stimme nie bearbeiten (#41), nur Aufnahmen auswählen. Schlüssel 2–6 für den Tageslauf Blockstadt (7:07) frei lassen: höchstens 6 Sprach-Anfragen je Lauf auf Schlüssel 7.
- Der Ordner „crash-for-parts“ auf dem iMac bleibt unangetastet. Arbeiten nur in `~/storys-blender`.
- Keine Musik und keine Geräusche erzeugen; Jonathan schickt sie als MP3. Der Song liegt nur verschlüsselt im Repo.
- Alles auf Branch `taeglich` committen (`[skip ci]`) und pushen.

## Stand

Steht in `baugeschichten/runde.json` (nächster Schritt, Haupt-Experiment) und `baugeschichten/folgen.json` (Folgen, Termine, Zahlen).
