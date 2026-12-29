# iMac-Arbeiter (Baugeschichten)

Damit die Arbeit nicht an Freigaben auf dem iMac hängen bleibt (Jonathan 29.12.), läuft auf dem iMac ein kleiner Arbeiter:

- `arbeiter.py` prüft jede Minute Branch `taeglich`, liest `auftrag.json` und führt jeden **neuen** Auftrag genau einmal aus.
- Nur feste Schritte: `bilder` (Blender rendert), `untertitel`, `video` (ffmpeg), `bogen` (Kontaktbögen für die Prüfung), `hochladen`.
- Ergebnisse, Status (`status-<id>.txt`) und Blender-Log landen im Release **`baugeschichten-arbeit`**. Die Cloud-Sitzung lädt sie
  ohne Rückfrage herunter, prüft sie und schreibt den nächsten Auftrag.
- Arbeitsordner auf dem iMac: `~/storys-blender/<ordner>/` (Code unter `code/`, Bilder unter `<aus>/frames/`).

Start (einmal, auf dem iMac):
```zsh
curl -sfL https://raw.githubusercontent.com/jonathanb-bot/animierte-serie/taeglich/baugeschichten/imac/arbeiter.py -o ~/storys-blender/arbeiter.py
nohup python3 ~/storys-blender/arbeiter.py > ~/storys-blender/arbeiter.log 2>&1 &
```
Stoppen: `kill $(cat ~/storys-blender/arbeiter.pid)`. Erledigte Aufträge stehen in `~/storys-blender/erledigt.txt`.
