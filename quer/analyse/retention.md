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

q04 wurde kaum empfohlen (186 gegen 10.150) – noch ohne eigenes Thumbnail (Pflicht erst seit 16.12.), Kurve noch nicht verfügbar.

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

## Muster → Vorgaben für jedes Beat-Sheet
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
