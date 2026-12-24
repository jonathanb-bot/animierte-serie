# test-kg01 „Langeweile“ – 1-Minuten-Test im Kurzgesagt-Aufbau (Auftrag Jonathan 24.12.)

Grundlage: `reports/Vorbild Kurzgesagt – genaue Analyse und Vergleich.md`. Übertragen wird die **erste Minute von Video C** (Fett) Schritt für Schritt,
mit unserem Thema, unseren Figuren (2D-Figuren in der 3D-Welt, neuer Look) und unseren Bildern. Format 16:9, ca. 60–65 s, kein Comic-Filter (4× Renderzeit).

## Was wir 1:1 vom Aufbau übernehmen (aus der Analyse)
| Schritt | Kurzgesagt (Video C) | test-kg01 |
|---|---|---|
| Behauptung + „Ja, …“ (0–5 s), Ort sofort im Bild | „Fett ist das gefährlichste Organ. Ja, Organ.“ – im Körper, Fettzellen mit Gesichtern | „Langeweile ist das nützlichste Gefühl … Ja, Langeweile.“ – **in deinem Kopf**: dunkelvioletter Raum, Gefühls-Wölkchen, Willi Wolke döst im Lichtkegel und grinst dann |
| Vorurteil als Alltagsbild + Comic-Wort | Frau auf dem Sofa, „HAHAHA“ | ich liege kopfüber auf dem Sofa, Uhr tickt, **„GÄÄÄHN“** baut sich Buchstabe für Buchstabe auf |
| Begriff als Figur mit Requisit | Fett mit Taktstock | Willi mit **Megafon**, Alarmlichter |
| „zu viel“ überflutet den Rahmen | Zellen ertrinken in Fett | **Bildschirme regnen herab** und begraben Willi |
| Zahl gegen Zahl, geteiltes Bild | 1 Milliarde gegen 750 Millionen | links „15 MIN NUR DENKEN“ (leerer Stuhl), rechts „STROMSCHLAG“ (roter Knopf) |
| Ironie im Bild | Konfetti „WUUHUU! HURRA!“ zu einer schlechten Nachricht | „67 %“ / „25 %“ erscheinen, Leute drücken den Knopf, **Konfetti + „HURRA!“** zu „Ein voller Erfolg.“, Quelle klein unten rechts |
| Dreiteilung mit Pillen-Etiketten | Stress / Gene / Mikrobiom | **Ablenkung / Gewohnheit / Neugier** (Handy / Sofa mit Uhr / Gehirn mit Sternenaugen) |
| Urzeit-Slapstick in **einer** Kamerafahrt | Urzeitfrau, Baum, Sturz „CRASH“, Busch | Steinzeit-Ich vor der Höhle, gähnt, klettert auf einen Felsen, rutscht ab, **„PLUMPS“**, landet im Beerenbusch, findet Beeren |
| Bildreim: dieselbe Pose heute | Frau auf dem Sitzsack, Pizzabote | ich in derselben Pose auf dem Sofa, das Handy leuchtet in der Hand |
| kurze Pointe, Riesengesicht | „Unser Gehirn liebt's.“, Sternenaugen + Burger | „Und dein Gehirn findet das großartig.“ Riesengesicht mit Sternenaugen im Handylicht, hinten regnet es aus Willi |
| offene Frage → Kapiteltitel im Raum | „Was ist Fett?“ hinter der Figur im Lichtkegel | „Was ist Langeweile?“ erscheint hinter Willi im Lichtkegel |

## Technik wie im Vorbild
- **Keine Untertitel** (`untertitel: false`), Text nur als Etiketten, Zahlen, Comic-Wörter, Kapiteltitel.
- **Wenig Schnitte** (Ziel 6–8 in 60 s statt ~13): jede Einstellung mit Kamerafahrt, Übergänge durch Abdunkeln auf Lichtkegel und durch Dinge, die durchs Bild fallen.
- **Satte Farben** auf dunklem Violett mit Neon-Akzenten (Türkis, Pink, Gelb) nur in den abstrakten Kopf-Szenen; Sofa- und Höhlenszene hell und warm.
- **Erzähler**: Sadaltager (`ART = "weltall"`), Du-Form, Ziel ca. 145 Wörter/min, Mini-Pointen („Ja, Langeweile.“, „Ein voller Erfolg.“).
- **Musik** durchgehend (`MUSIK=lustig` → hintergrund.wav beim Mischen), Pausen nach den Pointen (`EXTRA`).

## Figuren (Auftrag 23.12.)
Star: **Willi Wolke** (`STARS.willi`, sein Wetter zeigt Gefühle → regnet, als ihn keiner beachtet). LEUTE: Professor (Versuchsleiter mit Klemmbrett),
Koch und Skater (Versuchspersonen), Bibliothekarin (Versuchsperson). Dazu ich (heute) und ich als Steinzeitkind.

## Stand
- [x] Drehbuch `zeilen.py` (161 Wörter)
- [ ] Stimme (Gemini-Kontingent ab 24.12. ~9 Uhr) – bis dahin `plan_schaetzung.json`
- [ ] Szene `szene.js` + Standbilder
- [ ] Ton, Rendern (Workflow, Format quer), Ansehen
