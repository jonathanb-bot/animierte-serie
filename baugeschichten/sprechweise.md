# Sprechweise und Erzähler (gemessen an den viralsten Videos im Stil)

Auftrag Jonathan 30.12.: „immer weiter verbessern mit den viralsten Videos in dem Stil, von Sprechweise, Erzähler, dann verbessern und immer so weiter als laufende Aufgabe“ und „der Erzähler soll sehr gut sein, recherchier, was der beste Erzähler ist“.
**Entscheidung Jonathan 30.12.: „2 Stimme am besten, aber für andere Personen jeweils andere Stimmen“** → Erzähler ist Stimme 2 der Hörprobe („Kumpel“).

## 1. Der Erzähler

| Wer | Stimme | Regel |
|---|---|---|
| **Erzähler (= du)** | selbst entworfene Gemini-Stimme „Kumpel“, `voice_z73fblbn2v43`, gehört zum Projekt von `GEMINI_API_KEY_7` und geht nur damit | in jeder Baugeschichte mit Stimme gleich, das ist das Markenzeichen |
| Chef | Gacrux | nie der Erzähler |
| Rivale | Rasalgethi | nie der Erzähler |
| weitere Personen | je Person eine eigene Stimme (Liste `stimme.py`, 87 deutsche Stimmen in der Gemini-Bibliothek) | nie zwei Personen mit derselben Stimme in einem Video |

Entwurf der Stimme (falls sie einmal neu angelegt werden muss): „A fast-talking German comedian around thirty-five with a warm, punchy, medium-pitched voice and a bit of grit. Native Standard German, dry humor, lively melody, sounds spontaneous and amused.“ Kein Klon einer echten Person.

Vergleich: 87 deutsche Bibliotheksstimmen + 30 feste Stimmen + 2 Entwürfe, vier blinde Runden gegen das Vorbild (0–100): Kumpel 76, concierge-9 81/73/76, tutor-11 85/82/66, Zubenelgenubi 76/61/68, Algieba 76/46/62, Puck 62, Fenrir 61. Kumpel ist am schnellsten (244 W/min) und hat die wenigsten Pausen (3 %); Jonathan hat ihn beim Hören gewählt.
Modell: `gemini-3.8-flash-tts` (Speech Arena Platz 13, Design Arena Platz 1 der Sprachmodelle, Stand 30.12.). Bessere Plätze haben nur Modelle ohne Zugang für uns oder ElevenLabs (Regel: kein ElevenLabs).

## 2. So sprechen die Vorbilder

| | Wörter/min | Pausen-Anteil | Ø Satz | Melodie (Halbtöne) |
|---|---|---|---|---|
| BuiltByPorter „SkiDubai“ (2,1 Mio. am ersten Tag) | 238 | 3,3 % | 14 Wörter | 13,3 |
| MILIAN „Schiene“ (4,5 Mio.) und fünf weitere | 193–254 | 0–4 % | 10–35 | 11–14,5 |
| Architecture Timmy „Tencent Helix“ (5,6 Mio.) | 192 | 2 % | 12 | 12 |
| @stherline350 (deutsch) | 186–192 | 0,4–2 % | 6,5 | 12,5–14 |
| unser Museum, Fassung 2 | 168 | **26 %** | 6,4 | 16,5 |
| unser Zebra | 155 | **27 %** | 4,6 | 15 |
| **Museum, Fassung 3 (Kumpel)** | 215–245 | 3–6 % | 11 | 15,4 |

Der Unterschied war nie das Sprechtempo, sondern die Pausen: Jede Zeile war einzeln aufgenommen und bekam eine Lücke.

## 3. Regeln für Text und Aufnahme

1. **Erster Satz: „Wenn du [verrückter erster Schritt], [Katastrophe].“** in einem Atemzug.
2. **Kette statt Aufzählung:** „Blöd nur …“, „Doch …“, „Der Haken ist …“ → „Also …“. Jeder Satz hängt am vorigen.
3. Sätze 9–14 Wörter, höchstens ein Viertel kürzer als 6 Wörter. Mindestens zwei Vergleiche mit Alltagsdingen (Kürbis, Matratze, Müslischüssel) und ein falscher Weg mit „Nee, Spaß!“.
4. **Schluss:** „Glückwunsch! Du hast gerade [Bauwerk] entworfen.“, danach ein Folge-Satz, der zum Witz gehört („sonst wird dein Chef wieder lila“).
5. **Am Stück aufnehmen:** 2–5 Blöcke von 50–100 Wörtern, nie Zeile für Zeile. Zielwerte: 210–245 W/min, Pausen höchstens 6 %, Melodie mindestens 13 Halbtöne.
6. **Regie ins eigene Feld**, nie vor den Text (sonst wird sie mitgelesen): `annotations: [{"type": "speech_metadata", "style": …}]`, Schnittstelle `v1beta/interactions`. Bewährt: „speaking rapidly, cheeky and sarcastic, grinning, like a hyped friend telling an unbelievable story, big pitch jumps on key words, no pauses between sentences“.
7. Je Block 2 Aufnahmen, die flüssigere nehmen; Wortlaut mit Spracherkennung prüfen. Nie bearbeiten (#41): kein Tempo, keine Tonhöhe, kein EQ, nur Stille am Rand abschneiden.
8. Frech, aber für 13-Jährige: „du genialer Spinner“, „Mist“, „verdammt“; die harten Schimpfwörter der Vorbilder übernehmen wir nicht (#68).
9. Kontingent: rund 10 Aufnahmen am Tag je Schlüssel, neue ab 9:00 Uhr. „Kumpel“ hängt an Schlüssel 7, also zuerst die besten Texte aufnehmen und Schlüssel 7 nicht für Proben verbrauchen.

Werkzeuge: **`aufnahme.py <folgen-ordner>`** (nimmt nach `sprecher.json` alle Blöcke auf, wählt die flüssigste mit richtigem Wortlaut, setzt sie zusammen), `ausrichten.py` (Blöcke auf Einstellungen verteilen, Wortzeiten), `blender/takt.py` (Schnitt vor dem ersten Wort, `t_wort` legt Bildereignisse auf Wörter), `jury.py` (Ton-Prüfer).

## 4. Runden

| Runde | Datum | Vorbilder | Gelernt | Umgesetzt in |
|---|---|---|---|---|
| 1 | 30.12. | MILIAN, SlowMo Med, BuiltByPorter, Architecture Timmy, @stherline350 | Pausen weg, Sätze verketten, falscher Weg + Glückwunsch, ein Modell verwandelt sich, Vergleichs-Objekte | Museum Fassung 3, Elbphilharmonie, BMW-Vierzylinder |
| 2 | 01.01.2027 | @thewhysideofficial „Jets“, @izaiah.doyle „Karton-Villa“, @net.files6 „Große Mauer im Meer“, @bellaa08383 „Hässliche Brücke“ (9,3 Mio.) | Live-Messanzeige im Bild, die mit der Handlung hochzählt und am Höhepunkt den Grenzwert reißt; Schlüsselwörter im Untertitel farbig | Pisa (Folge 6): Neigungs-Anzeige in Grad |
