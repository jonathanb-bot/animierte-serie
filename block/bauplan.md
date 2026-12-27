# Bauplan für die Handlung (ab 23.12.)

Grundlage: `reports/Blockstadt Handlung richtig aufbauen.md`. Die Sekunden sind Arbeitswerte aus Handwerk und eigenen Folgen, keine bewiesenen Zahlen. Was in unseren 25 Drehbüchern am häufigsten fehlte: eine Entscheidung mit Preis (20), ein Versuch, der schiefgeht (20), ein früher Einsatz (19), ein Gegner (18), Zeitdruck (17).

## 0. Erst die Idee
Struktur rettet keine schwache Idee: Hits und Flops derselben Kanäle sind gleich gebaut. Deshalb 3 Ideen notieren und die nehmen, die alle Fragen besteht:
- Will ein Zwölfjähriger das **haben** (Geld, Macht, Wunsch, Vorteil gegen Erwachsene)?
- Versteht man es in einem Satz mit höchstens 12 Wörtern, und sieht man es im ersten Bild?
- Steckt die Schlusswendung **in der Regel selbst** (wörtlich genommen, für alle gültig, kehrt sich um)?
- Nur eine Regel, höchstens eine Ausnahme, und die sieht man.

## 1. Der Ablauf (75 s, 165–175 Wörter, 16–18 Zeilen)

| Sekunde | Was passiert | Verbindung |
|---|---|---|
| 0–4 | Regel oder unmögliches Bild | „Und ich …“ |
| 4–10 | Geständnis: was du bis wann willst | „Also …“ |
| 10–20 | Es klappt, du hast den Vorteil. **Saat:** ein Hinweis, als Witz oder Pech getarnt | „Also noch mehr …“ |
| 20–32 | Neue Art von Folge: Familie oder Stadt macht mit, der Gegner hält dagegen | „Aber …“ |
| **32–40** | **Es kippt**, und zwar durch deine eigene Tat. Was verloren geht, wird gesagt | „Wenn nicht bis …“ |
| 40–54 | Zeit läuft. **Ein Versuch scheitert sichtbar**, dann zwei Auswege, beide kosten etwas | Stille |
| **54–58** | **Du entscheidest**, man sieht deine Hand | „Also …“ |
| 58–66 | Es klappt, aber etwas ist weg (**Preis**) | „Nur eins …“ |
| 66–75 | **Ernte:** Die Saat kommt zurück, das erste Bild bekommt einen neuen Sinn. Danach nichts mehr | Ende |

- **Neue Erzählerstimme:** Zubenelgenubi sprach in der Hörprobe schneller (etwa 175 Wörter pro Minute). 175 Wörter könnten damit nur etwa 66 s ergeben. Nach der ersten Folge messen, zuerst Bilder und Pausen länger halten, dann bis 190 Wörter auffüllen und `0.413` in `drehbuch_pruefen.py` anpassen. Die Stimme nie bearbeiten (#41).
- **Steigerung heißt: andere Art, nicht größere Zahl.** Ich habe den Vorteil → andere machen es nach → jemand leidet darunter → es trifft mich → ich muss etwas aufgeben.
- **„Ich → Familie → Stadt → Welt“ (#48)** gilt weiter, aber jeder Schritt muss danach etwas für dich ändern. „Die ganze Welt redet darüber“ ohne Folge streichen.
- **Zeitdruck** hängt an einer Folge („sonst kommt kein Krankenwagen durch“), nicht an einem Countdown.
- **Saat** zweimal zeigen: einmal hören, einmal nur sehen. Ernte in höchstens 10 Wörtern. Braucht sie ein „weil“, fehlt die Saat.

## 1b. Wachstum (Issue #68, `taeglich/wachstum.md`)
- **Ausgang streuen:** sieg / niederlage / gegner_faellt / offen / doppelte_wendung, nie dreimal hintereinander derselbe (in `verlauf.json` → `ausgang`). Eskalation nicht immer gleich staffeln.
- **Regel im ersten Bild und im ersten Satz.** Pro Folge ein **Teil-Moment** (Bild oder Satz, den man Freunden schickt): `HANDLUNG["teilmoment"] = Zeile`.
- **Zweiteiler alle zwei Wochen erlaubt** (Test): Teil 1 endet mit einer echten Frage, jede Folge bleibt für sich verständlich, nie „Folge mir für Teil 2“.
- Zielgruppe Teens ab 13: keine Altersangabe unter 13, keine Kraftausdrücke, keine nachahmbaren Stunts.

## 2. Je Art

- **In meiner Stadt …:** Regel mit etwas Sichtbarem (Stein, Zahl, Farbe). Du nutzt sie aus, die Nebenwirkung versperrt dir den Weg, der schnelle falsche Ausweg steht gegen den langsamen ehrlichen. Entwurf: `entwurf/zehn-kilo`.
- **Was wäre, wenn du …:** ein Wunsch-Gegenstand. Aus Versehen gerät etwas Schönes hinein, alle benutzen ihn, die Rechnung kommt zu dir, du gibst ihn her, das Versehen zahlt sich aus. Entwurf: `entwurf/briefkasten-morgen`.
- **Geschichte:** nicht mit dem Datum als Vortrag, sondern mit einem Gegenstand in deiner Hand und einer Entscheidung. Ein Fakt darf nur vorkommen, wenn du ihn für den nächsten Schritt brauchst. Überliefertes und Erfundenes in zwei Spalten trennen; Erfundenes in der Beschreibung nennen. Entwurf: `entwurf/kommt-nie-wieder`.

## 3. Figuren: du + höchstens zwei, dazu ein Gegner mit Gesicht

| Figur | will | Schwäche | sieht man daran |
|---|---|---|---|
| du | ernst genommen werden, einmal gewinnen | hält jede Lücke für genial, liest nicht zu Ende | drückt oder unterschreibt, bevor du denkst |
| Opa | noch einmal der Held sein | prahlt, benutzt alles falsch | Hand auf der Brust, schläft im falschen Moment ein |
| Mama | Ordnung und zehn Minuten Ruhe | kann keine Verhandlung verlieren | hält die offene Hand hin: „Zahlen.“ |
| Papa | cool sein, schneller Erfolg | überschätzt sich sofort | „Kein Problem!“, nächstes Bild: steckt fest |
| Bruder | alles, was du hast, sofort | sagt im falschen Moment die Wahrheit | zupft am Ärmel, zeigt drauf |
| Oma | dass alle essen, und Opa schlagen | gibt nicht zu, dass sie schummelt | strickt weiter, während alles einstürzt |

- Neu und Vorschlag: „Zahlen.“, „Kein Problem!“, Bruder und Oma. Beide haben noch **keine geprüfte Stimme**, bis dahin spielen sie stumm oder werden zitiert.
- **Rollen tauschen:** Wer verbietet, wer verdirbt es, wer kennt das Geheimnis? Nie dieselbe Rolle zweimal hintereinander. Opa kennt das Geheimnis höchstens in jeder fünften Folge; „Opa wird ganz blass“ ist verbraucht.
- **Gegner:** will etwas Verständliches, behauptet oder wettet früh etwas, gewinnt erst einen Vorsprung und stolpert am Ende über **seine eigenen Worte oder seinen eigenen Trick**. Verloren gehen nur Wette, Hut oder Gesicht. Danach eine kleine Geste, kein Auslachen von Schwächeren.
- **3–5 Familienzeilen mit 3–8 Wörtern**, davon einmal zwei direkt nacheinander, die sich widersprechen. Eine Zeile, die nur informiert, übernimmt der Erzähler.
- 2–3-mal widerspricht das Bild dem Erzähler („Ich bin ganz ruhig“, Bild: im Kühlschrank versteckt). Nie bei geschichtlichen Fakten.

## 4. In `zeilen.py` eintragen und prüfen

```python
HANDLUNG = {
    "satz": "Weil ich X will, tue ich Y, dadurch passiert Z, also muss ich A oder B wählen",
    "wunsch": "was du bis wann willst", "gegner": "wer dagegen ist und warum",
    "einsatz": 1, "saat": 5, "versuch": 3, "kippt": 8, "entscheidung": 11, "preis": 13, "ernte": 16,   # Zeilennummern ab 0
}
```
`python3 block/drehbuch_pruefen.py block/folge-NN` prüft Lage und Reihenfolge. Es sieht nicht, ob die Geschichte gut ist: Die acht Fragen am Ende ehrlich beantworten.
