# Auftrag für eine Claude-Sitzung auf dem iMac: Film rendern

Jonathans 3D-Film „Ich habe KEINEN Schatten“ ist komplett als Python-Code für Blender gebaut und soll auf diesem Rechner gerendert werden. Kein Blender-Programm nötig, es läuft als Python-Modul in einer eigenen Umgebung (`~/.film-schatten`, ohne Administratorrechte).

1. Code holen: `git clone -b claude/dreamy-euler-wfn7hg https://github.com/jonathanb-bot/animierte-serie ~/Film-Schatten` (gibt es den Ordner schon: `git -C ~/Film-Schatten pull`).
2. `cd ~/Film-Schatten/film-schatten && bash hilfe/einrichten.sh` lädt Blender als Modul (ca. 400 MB) und zeigt die Grafikkarte. Apple-Chip: Blender 5.3.1 mit Python 3.13. Intel-Mac: Blender 4.5 mit Python 3.11, das passiert automatisch.
3. `bash hilfe/pc.sh messen --breite 1920` rendert ein paar Bilder und schätzt die Dauer. Beim ersten Mal baut Metal einige Minuten lang seine Programme. Über 14 Stunden: mit `--breite 1600`, sonst `--breite 1280` messen.
4. Rendern im Hintergrund: `bash hilfe/pc.sh start --breite <gewählt> --prozesse 2` (der Mac bleibt wach). Fortschritt: `bash hilfe/pc.sh stand`, anhalten: `bash hilfe/pc.sh stopp`. Nach einem Abbruch einfach wieder starten, fertige Bilder bleiben.
5. Wenn alle Bilder da sind: `bash hilfe/pc.sh film` schreibt `raus/film.mp4` (vorher den Ton bauen: siehe `ton/`, `python ton/mischen.py`).

Nichts an anderen Projekten auf diesem Rechner ändern. Fehler im Code nur beheben, wenn nötig, und auf den Branch `claude/dreamy-euler-wfn7hg` pushen.
