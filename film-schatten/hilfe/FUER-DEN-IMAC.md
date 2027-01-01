# Film auf dem iMac rendern

Jonathans 3D-Film „Ich habe KEINEN Schatten“ ist komplett als Python-Code für Blender gebaut. Das Programm Blender ist nicht nötig, es läuft als Python-Modul in einer eigenen Umgebung (`~/.film-schatten`, ohne Administratorrechte).

## Ein Befehl für alles (Terminal)
```
git clone -b claude/dreamy-euler-wfn7hg https://github.com/jonathanb-bot/animierte-serie ~/Film-Schatten; bash ~/Film-Schatten/film-schatten/hilfe/auto.sh
```
Richtet Blender ein (ca. 400 MB), misst die Geschwindigkeit (Probebilder in `raus/probe/`), wartet auf das Startzeichen (`hilfe/start.json` → `"bereit": true`), wählt die höchste Auflösung, die in die erlaubte Zeit passt, rendert und schneidet. Ergebnis: `~/Film-Schatten/film-schatten/raus/film.mp4`. Abbrechen mit Ctrl+C, derselbe Befehl macht weiter.

## Für eine Claude-Sitzung auf diesem Rechner
Einzelschritte: `bash hilfe/einrichten.sh`, `bash hilfe/pc.sh messen --breite 1920`, `bash hilfe/pc.sh start --breite 0 --prozesse 2`, Fortschritt `bash hilfe/pc.sh stand`, anhalten `bash hilfe/pc.sh stopp`, schneiden `bash hilfe/pc.sh film`. Erst rendern, wenn `hilfe/start.json` auf `"bereit": true` steht, vorher ändern sich Szenen und Zeiten noch. Apple-Chip: Blender 5.3.1 mit Python 3.13. Intel-Mac: Blender 4.5 mit Python 3.11, das passiert automatisch. Beim ersten Mal baut Metal einige Minuten lang seine Programme. Nichts an anderen Projekten auf diesem Rechner ändern. Fehler im Code nur beheben, wenn nötig, und auf den Branch `claude/dreamy-euler-wfn7hg` pushen.
