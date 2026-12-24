# bsp-luege – Nachbau 1:1 des Tutorial-Beispiels, ohne Stimme (Jonathan 24.12.)

Vorlage: das fertige Kurzvideo aus dem YouTube-Tutorial `-fgNFJCQZGk` (11:52–12:24) „What if every lie made you smaller?“.
Analyse: `reports/Vorbild Kurzclips 3D-Kulisse und 2D-Figuren – Analyse und Beispiel.md`.

- Ausnahme von der Regel „Handlung von Vorbildern nie 1:1“, weil Jonathan es ausdrücklich so wollte. Vor einem Upload bedenken: Es ist eine fast genaue Kopie eines fremden Videos.
- Keine Stimme. Der Erzähltext steht als Untertitel im Bild (1–3 Wörter, Großbuchstaben, weiß, aktuelles Wort gelb und größer, wie die CapCut-Untertitel im Vorbild).
- Figuren wie im Vorbild: weißer Kopf (`B.neuerLook({ haut: 1.0 })`), Punktaugen (`punktAugen: true`), Strich-Arme/-Beine; Leo rotes T-Shirt + blaue Shorts, Mitbewohnerin gelbes Oberteil + brauner Rock (`kleid` + `rock: true`) + Bob.
- Küche nur in dieser Folge gebaut (`szene.js`, bei 12000/12000): braune Fliesen, helle beige Schränke, Fenster mit Tageslicht links hinten, Spüle, Kochfeld, Edelstahl-Kühlschrank, Hängelampe.
- 3 Einstellungen mit stehender Kamera wie im Vorbild: Halbtotale → Froschperspektive → Halbtotale. Schrumpfen als Stauch-Streck-Ruck unter 0,5 s, ohne Rauch.
- `zeitplan.py` macht `plan_final.json` (Lesetempo ~2,8 Wörter/s), `tonspur.py` macht `ton.m4a` (Musik −6 dB + Geräusche, −15 LUFS).
- Rendern: Workflow „Querformat 3D rendern“, folge=bsp-luege, format=hoch.
