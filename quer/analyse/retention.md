# Zuschauerbindung der langen Querformat-Videos (Issue #58)

Wird vor jedem Beat-Sheet aktualisiert (`taeglich/laeufe/quer.md` Schritt 3b). Ziel: wissen, wann die Leute im Schnitt das Video
verlassen, und kurz davor etwas Spannendes einbauen.

## Datenquelle
**vidIQ** (`vidiq_channel_analytics`, Kanal `storys4youytube` = `UCqPjm7dlgjcp234Gy4NYslg`, seit 18.12. verbunden):
`report: audience_retention`, `filters: video==<ID>`, Metriken `audienceWatchRatio, relativeRetentionPerformance, startedWatching, stoppedWatching`
→ 100 Punkte (1 % der Länge). 5 Credits pro Abruf, vorher `vidiq_balance` (10 Credits Reserve). Übersicht aller langen Videos:
`dimensions: [video]`, `filters: creatorContentType==videoOnDemand`, Metriken `views, averageViewDuration, averageViewPercentage, subscribersGained`.
Unter ca. 1.000 Aufrufen liefert YouTube keine Kurve (leer). Zuordnung Sekunde → Zeile über `block/quer-qNN/plan_final.json`.
`relativeRetentionPerformance`: 0,5 = so gut wie gleich lange YouTube-Videos, darunter schlechter.

## Übersicht (YouTube, 20.11.–17.12.2026)

| Folge | Video-ID | Länge | Aufrufe | Ø Wiedergabe | Abos gewonnen |
|---|---|---|---|---|---|
| q03 „100 Wörter“ | `Qm7N0_U6aAE` | 8:21 | 10.150 (Studio: ca. 22.000 seit Erstellung, 21.818 aus Empfehlungen) | **3:55 = 47,0 %** | 29 |
| q04 „22 Uhr Strom aus“ | `rbjpcBEhneM` | 8:05 | 186 | 3:20 = 41,3 % | 0 |

(Stand 18.12., inzwischen überholt: siehe „Stand 23.12.2026“.)

## q03 – exakte Kurve (vidIQ 18.12.)
Bindung: 0:25 → 82 %, 0:30 → 78 %, 1:00 → 69 %, 1:15 → 66 %, **1:20 → 59 %**, 1:50 → 50 %, 2:30 → 48 %, 4:10 → 42 %, 6:00 → 37 %, Ende 30 %.
Relativ zu gleich langen Videos: 0,37–0,48 (unter Durchschnitt), **am schwächsten 1:40–2:00 (0,34)**, **am stärksten 5:30–5:40 (0,555, über Durchschnitt)**.

| Abschnitt | Abbrüche | Was im Video passiert | Ursache |
|---|---|---|---|
| 0:00–0:25 | 305/257/311/240/265 | Hook: Regel, „heute um 8 nur noch 3 Wörter“, Versprechen | normal, aber hoch |
| 0:25–1:00 | 165/146/138/97 | „Aber von vorn“ → Papa „Kaffee“, Mama Hände, Bello, Mia | ruhiges Vorstellen ohne Gefahr |
| **1:15–1:20** | **391 (größter Einzelabfall)** | Kapitel „7:30 Uhr“: Ben hat eine Regel … hält mir sein Handy hin, Minecraft-Update | **belanglose Alltagsszene direkt nach Kapitelwechsel** |
| **1:40–1:50** | 182 + 143 | „Drei. Über meinem Kopf stand eine Drei.“ → Ben klopft → Kapitel „8:00 Uhr, Herr Krause“ | **Enthüllung war schon im Hook verraten** (keine neue Info) + Kapitelwechsel in eine Erklär-Szene |
| 3:36–3:41 | 93 | Ich male Oma ein Bild (ruhig) | ruhige Strecke |
| 5:36–5:41 | nur 47, Bindung steigt auf 43 % | Mias Ball rollt auf die Straße, Bus kommt | **Action hält und wird nochmal angesehen** |
| 8:01–8:16 | 75/102/167 | „Seitdem …“ nach der Auflösung | Ende zu lang |

## Stand 23.12.2026: q03, q04, q05 im Vergleich
| Folge | Aufrufe (23.12.) | Ø Wiedergabe (bis 20.12.) | Abos (bis 20.12.) | 1. Tag |
|---|---|---|---|---|
| q03 „100 Wörter“ | 75.238 | 3:51 = 46,0 % | 99 | 25 |
| q04 „22 Uhr Strom aus“ | 11.345 | 3:41 = 45,7 % | 10 | 82 |
| q05 | 7.332 (nach 3 Tagen) | 3:46 = 41,7 % (nur erste Stunden) | – | 824 |

- **Lange Videos zünden spät:** q03 lag 12 Tage fast still (5–280 pro Tag) und kam dann auf 16.030 am 19.12.; q04 zündete an Tag 4. → erst nach 14 Tagen beurteilen.
- Quellen: ca. 83 % Startseite/Abo-Feed, 15–20 % „ähnliche Videos“, Suche fast nichts → **Titelbild + Titel + erste 30 s entscheiden**, Suchwörter kaum.
- Ein neues langes Video hat dem alten bisher nicht erkennbar geschadet (wenige Datenpunkte).

## q04 – exakte Kurve (vidIQ 23.12., 486 s)
| Stelle | Bindung | Was passiert | Folgerung |
|---|---|---|---|
| 0:05–0:29 | 98 → 79 % (größter Verlust) | Hook erklärt die Regel | schon im Hook handeln, nicht nur ansagen |
| 0:29–0:34 | 79 → 73 % | „Aber von vorn“, ruhige Beschreibung | **keine Rückblende nach dem Hook** |
| 1:37–1:42 | 59,8 → 54,6 % | Wechsel in ruhige Szene | Steigerung bei ca. 1:30 |
| 2:30 | 50 % | – | – |
| 3:15–3:30 | relativ am schwächsten (0,35) | Satellit, Nachrichten, Aufzählung | keine Aufzählung ohne „ich“ |
| 5:21–5:30 | relativ am stärksten (0,52), wird nochmal angesehen | Enthüllung mit den Fahrrädern, alle treten | **eine sichtbare, verrückte Enthüllung schon in Minute 2** |
| ab 7:51 | 30,7 → 22,6 % | Nachspann nach der Auflösung | Schluss höchstens 15 s |

## Muster → Vorgaben für jedes Beat-Sheet
0. **Neu (23.12., q03 und q04 gleich):** nie „Aber von vorn“ oder Rückblende nach dem Hook – die Geschichte läuft ab Sekunde 0 einfach weiter.
   Um 1:30 eine neue sichtbare Gefahr. Zwischen 3:00 und 3:30 keine Aufzählung/Nachrichten-Montage. Das stärkste „Wie bitte?!“-Bild der
   Folge kommt einmal vor 2:30 und einmal gegen 5:20.
1. **Kritische Zone 0:25–2:00** (hier gehen ca. 30 Punkte verloren, danach nur noch ca. 0,4 pro 10 s). Spätestens bei 0:30 die erste echte
   Gefahr; bei **ca. 1:05–1:10** und **ca. 1:30–1:40** je eine harte Steigerung (5–15 s vor den gemessenen Abfällen 1:15 und 1:40).
2. **Den Höhepunkt des ersten Akts nicht im Hook verraten.** Der Hook stellt eine Frage, die erst später beantwortet wird
   (q03 verriet „nur noch 3 Wörter“ → als es passierte, gingen die Leute). Jede Enthüllung muss neue Information bringen.
3. **Kapitelwechsel sind Absprungstellen:** erste Zeile jedes Kapitels = Handlung/Gefahr, nie Zeitansage + Alltag; das Kapitel davor endet
   mit offener Frage. Keine belanglosen Alltagsszenen (Handy zeigen, Update) in den ersten 2 Minuten.
4. **Nach einer Enthüllung nie erklären** (Regel-Herkunft, Lehrer-Vortrag): Erklärungen in Handlung verpacken oder nach Minute 3.
5. **Action-Szenen halten am besten** (q03 5:36 über Durchschnitt): die erste echte Action (Rennen, Fahrzeug, Fallen, Verfolgung) schon
   **vor Minute 2**, danach etwa alle 90 s eine.
6. **Like/Abo-Satz** (#58): bei ca. 0:35–0:50 direkt nach einer offenen Frage, höchstens 6 s, sofort zurück in die Spannung.
7. **Ende:** nach der Auflösung höchstens 15 s.
8. **Ziel q05:** Ø über 50 %, bei 1:20 über 65 %, bei 2:00 über 57 %, relative Bindung ≥ 0,5 in Minute 1–2.

## Stand 24.12.2026 (Lauf q07)
- vidIQ nur 4 Credits (Kurve kostet 5, neue Credits ab 1.1.) → keine neue Kurve. q05 (`rxTnyRPljnc`): 7.332 Aufrufe nach 3 Tagen (Zernio 23.12.),
  q06 erst seit 23.12. online (unter 1.000, noch keine Kurve). Die Muster 0–8 oben gelten unverändert; q07-Beat-Sheet (`block/quer-q07/plan.md`)
  legt Steigerungen bei 0:30, 1:05, 1:35, 1:45–2:05 (Action), 2:40 (Bild), 3:20 (Kippen statt Aufzählung), 4:20 (Papa am Fahnenmast), 5:20 (Leinwand).
- Nächster Lauf mit Credits (ab 1.1.): Kurven von q05 und q06 holen und hier eintragen.

## Stand 26.12.2026 (Wochenanalyse)
- Zernio 26.12.: q03 83.133 · q04 14.063 (14 Tage) · **q05 11.758 nach 5,7 Tagen** (schneller als q04, das 11.345 erst nach 11 Tagen hatte) ·
  **q06 nur 211 nach 2,7 Tagen** (erstes langes Video mit 2D-Figuren/neuem Look, Mi 23.12. 17:12 vor Heiligabend). Erst nach 14 Tagen (6.1.) beurteilen (#63).
- vidIQ weiter 4 Credits → keine Kurven. **Ab 1.1. zuerst q05 und q06** (je 5 Credits) holen und hier eintragen.
- Neu aus den Shorts (gilt auch hier, Muster 0 bestätigt): b24 verlor nach einer Rückblende direkt nach dem Hook 9 Punkte in 2 s → nie zurückspringen.

## Stand 31.12.2026 (Lauf q08)
- vidIQ weiter 4 Credits (Reset 01.01. ca. 18 Uhr UTC) → keine neuen Kurven; Zernio-Zahlen in `posten/analyse.json` noch vom 26.12. (nichts Neues).
- q08-Beat-Sheet (`block/quer-q08/plan.md`) setzt die Muster 0–8 um: Drohung 0:41, Like/Abo 0:49, Action 1:18–1:40 (vor dem 1:15/1:20-Abfall),
  „Wie bitte?!“ Papa 10 km 2:19–2:45, Gegner-Zug statt Aufzählung 3:10–3:30, Kippen + Sturz 3:58–4:25, zweites Bild ca. 5:20, Tiefpunkt ca. 5:50.
  Schluss nach der Auflösung ca. 30 s (Preis muss gezeigt werden) – bei der Kurve von q08 prüfen, ob dort viele gehen.
- **Nächster Lauf mit Credits (ab 01.01. abends):** Kurven von q05, q06, w01 (je 5 Credits) holen und hier eintragen.

## Stand 02.01.2027 (Wochenanalyse, vidIQ/YouTube-Analytics bis 01.01.)
- **q05** (`rxTnyRPljnc`): 17.187 Aufrufe nach 13 Tagen, Ø 36,5 % (198 s), 33 Abos. Verkehr: **Startseite/Abo-Feed 12.636**, vorgeschlagene Videos 3.249, Suche 188.
- **q06** (`GeMzvXAEWko`): 306 nach 10 Tagen, Ø 36,3 % (175 s), 0 Abos. Verkehr: Startseite 115, Kanalseite 108, vorgeschlagen 64.
  - Kurve: 0:14 88 % → **0:29 71 % → 0:39 54 %** (größter Fall, −34 Punkte in 25 s), 1:00 ca. 50 %, 2:00 ca. 41 %, 4:00 ca. 32 %, Ende 23 %.
  - Zeilen: 0:13,6 Vorschau „Denn am Ende dieser Nacht …“, 0:19 „Und am Ende gehörte unser Haus …“, 0:23,4 Like/Abo, **0:28,3 „Heiligabend, sechs Uhr. Wir kommen von meiner Oma zurück …“** = Neustart mit Zeitansage + Alltag.
- **w01** (`QDuxtUaHbAI`): 215 nach 6 Tagen, **Ø 13,7 % (74 s von 9:06)**, Startseite 32. Schwächste Bindung aller langen Videos.
- **q07** (`YlP78iJ5JAo`): 319 nach 2 Tagen (noch nicht in Analytics).
- **Neues Muster 9:** Nach Vorschau + Like/Abo nie mit Zeitansage und Alltag neu anfangen. Der Satz nach dem Like/Abo-Satz ist Handlung des Gegners oder Gefahr im Bild. q05 hatte Gegner, Betrag und Frist in den ersten 15 s.
- **Auslieferung:** q06/w01/q07 bekamen fast keine Startseiten-Aufrufe (q05: 12.636). Da die Bindung von q06 so gut ist wie bei q05, liegt es eher an Thumbnail/Titel/Look (2D/Comic) als am Video. q08 (3D) ist der Test.
