# Render-Auftrag „NULL“, Folge 1

**Nicht vor Samstag, 2.1.2027, 12:00 UTC (13 Uhr deutscher Zeit) und erst, wenn „Ich habe KEINEN Schatten“ durch ist** (Jonathan): Läufe 53194612745, 53213421847, 53214671849 „completed“ und kein weiterer Lauf dieses Films auf `claude/dreamy-euler-wfn7hg` aktiv oder wartend. Diese Läufe nie abbrechen.

Start: `cp hilfe/auftrag-ganz.json hilfe/actions.json`, committen, auf `claude/film-null` pushen. Der Push startet `.github/workflows/film-null.yml`:
1. `plan` teilt alle Bilder auf Maschinen auf, 2. `bilder` rendert auf 18 Rechnern gleichzeitig (2 bleiben für die Posts frei), 3. `schnitt` mischt den Ton, setzt alle Bilder zusammen und lädt `film-null` (fertiges MP4) hoch.
Fehlen am Ende Bilder, nennt `schnitt` Satz und Anzahl: fehlgeschlagene Teile neu starten (`…/actions/runs/{id}/rerun-failed-jobs`).
Nur einzelne Nummern neu rendern: in `actions.json` `"saetze": "616,701-704"` eintragen (dann ohne Schnitt).
