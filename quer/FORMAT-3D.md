# Querformat lang im 3D-Stil (Umstieg, Jonathan 24.11. abends)

Jonathan: Die langen Querformat-Videos sollen ab jetzt aussehen wie die Blockstadt-Folgen (3D-Klötzchenwelt, Detailgrad wie im
Keller-Bild bzw. im Vorbild-TikTok), nur länger und mit längeren Geschichten. **Kompletter Umstieg**, der alte Stil (Drehbuch-Engine,
`render.mjs`) wird für neue lange Folgen nicht mehr benutzt.

> **Nur noch Deutsch (Jonathan 17.12., Issue #57):** keine englischen Querformat-Videos mehr, Englisch nur als Shorts.

## Figuren: 2D in der 3D-Welt (Jonathan 20.12., Issue #59) – gilt ab q07 und für alle neuen Blockstadt-Folgen

- **Stil:** gezeichnete Pappfiguren im Rundkopf-Stil (großer runder, weich schattierter Kopf, dünne Strich-Arme und -Beine, Kleidung mit Verlauf, dicke dunkle Kontur), die sich immer zur Kamera drehen. Welt, Kulissen, Kamera und Licht bleiben 3D.
- **Einschalten:** ganz oben in `szene.js` (vor dem Anlegen jeder Figur) `B.Fg.zweiD();`. Danach liefern `Fg.figur(o)` und die Menge (`Z_.menge`) automatisch 2D-Figuren; `Fg.pose`, `Fg.handPos`, `Fg.kopfPos`, `liegen`, `sitz`, `lauf`, `renn` funktionieren wie gewohnt.
- **Familie (immer gleich):** `const { ich, opa, mama, papa, bruder, oma } = await import("../bibliothek-2d/figuren.js");` – ich: offener oranger Hoodie über schwarzem Shirt, Kopfhörer, rote High-Tops, Stachelhaare; Opa: Glatze, Brille, weißer Bart, braune Weste; Mama: Zopf, pinkes Punkte-Oberteil; Papa: weißes Hemd, Karohose; Bruder: rot-weiß gestreift; Oma: grauer Dutt, lila.
- **Stadtrollen:** `import { ROLLEN } from "../bibliothek-2d/rollen.js"; Fg.figur({ ...ROLLEN.polizist })` – Polizist(in), Bäcker, Ärztin, Lehrer, Bauarbeiter, Bürgermeister, Reicher, Clown, Ritter, König, Nachbar(in), Kind, Mädchen, Baby, Oma2, Hausmeister. Neue Rollen dort ergänzen.
- **Gesichter (`ges`):** froh, lachen, reden, reden2, cool, grinsen, zwinkern, stolz, begeistert, verliebt, idee, staunen, geschockt, angst, panik, schwitzen, peinlich, verwirrt, nachdenken, ernst, wuetend, schreien, schadenfroh, traurig, weinen, kneifen, ekel, muede, schlaf, schwindelig, ko, gierig. Blinzeln läuft automatisch, Blick mit `blickX/blickY`, Mund beim Sprechen mit `mund: "reden"`/`"o"`.
- **Hände/Symbole:** `handL/handR`: offen, faust, zeigen, peace, daumen, tasche; `symbol`: "!!", "?", schweiss, wut, zzz, herzen, sterne, idee, noten.
- **Prüfen:** Übersichtsblätter `node block/bibliothek-2d/blatt.cjs gesichter ich|opa|…`, `… figuren`, `… rollen`; Testszene `FOLGE=bibliothek-2d FORMAT=quer node block/mitten.cjs 2,6,10,14,18`. Weiterhin: nichts steckt ineinander (#46/#49) – Pappfiguren haben keine Tiefe, also besonders auf Möbel/Tische vor der Figur achten.
- **Stimme:** Erzähler „ich“ = Gemini „Zubenelgenubi“ (Jonathan 20.12., Issue #60), automatisch in `block/stimme.py`.
- **Thumbnails** zeigen dieselben 2D-Figuren (ChatGPT-Prompt mit den Figurenbeschreibungen oben, Vorlage `block/bibliothek-2d/blatt_figuren.png` anhängen).

## Spannung und Wirkung (Jonathan 17.12., Issue #56) – gilt ab q05, vor allen anderen Bild-Regeln

> **Aus der Wochenanalyse 02.01.2027 (q06-Kurve):** Nach Vorschau und Like/Abo-Satz nie mit Zeitansage + Alltag neu anfangen (q06 bei 0:28 „Heiligabend, sechs Uhr …“: 71 % → 54 % bis 0:39). Der Satz nach dem Like/Abo-Satz zeigt den Gegner oder die Gefahr. Gegner, Betrag und Frist in den ersten 15 s (wie q05, 17.187 Aufrufe). Einzelheiten `quer/analyse/retention.md`.

Jonathan: „viel mehr Effort in die langen Querformat-Videos, viel spannendere Storys, nicht so viel auf die Belichtung setzen,
sondern mehr auf die Wirkung, Hintergrund, Figuren, einzelne Bewegungen.“ Lieber eine Woche später veröffentlichen als schwächer.

### Geschichte
1. **Erst 3 Ideen, dann schreiben.** Je 3 Sätze: die Regel/Prämisse, was für dich und deine Familie auf dem Spiel steht, die
   größte Wendung. Die spannendste nehmen, Begründung als `warum` in `quer/folgen.json`. Die vorgemerkte Idee im Plan ist nur ein Vorschlag.
2. **Beat-Sheet vor dem Text** (`block/quer-qNN/plan.md`): Spannungskurve mit Zeitmarken. Pflicht:
   - **Einsatz sofort hoch und persönlich:** Jemand aus deiner Familie verliert etwas Echtes (Wohnung, Job, Freiheit, Erinnerung), wenn du scheiterst.
   - **Uhr läuft:** Frist oder Countdown, der im Bild und im Text immer wieder auftaucht.
   - **Gegenspieler mit Gesicht** (Person mit eigenem Plan, nicht nur „die Regel“), der zwischendurch gewinnt.
   - **3 große Wendungen**, mindestens eine deutet alles Bisherige um. **Tiefpunkt bei ca. 70 %**: alles scheint verloren.
   - **Jede Kapitelgrenze endet mit einer offenen Frage/Gefahr** (Cliffhanger), nie mit einem ruhigen Satz.
   - **Finale als Wettlauf mit Handlung im Bild** (rennen, klettern, verstecken, bauen), nicht nur Erzählung.
3. **Ereignisse statt Zustände:** höchstens 2 beschreibende Sätze hintereinander („Unser Haus leuchtete.“), dann muss etwas *passieren*.
   Dialoge und Figurenstimmen dürfen mehr werden (bis 12 Zeilen), wenn sie die Spannung tragen.

### Absprung-Analyse und Like/Abo (Jonathan 17.12., Issue #58)
- **Vor dem Beat-Sheet:** auswerten, wann die Leute die bisherigen Folgen im Schnitt verlassen (Ø Wiedergabedauer, stärkste Abfälle der
  Bindungskurve, was dort passiert) → `quer/analyse/retention.md`. Kurz **vor** jeder typischen Absprungstelle passiert etwas Spannendes.
- **Like/Abo-Satz relativ am Anfang** (nach Hook und Versprechen, ca. 25–45 s): Liken und Abonnieren unterstützt mich sehr und kostet euch
  nichts. Ersetzt für das Querformat „Ums Abonnieren bittet nur die Beschreibung“. Am Ende weiterhin kein Aufruf.

### Bild: Wirkung statt Licht
4. **Licht ist kein Motiv.** Keine Einstellung, die nur vom Leuchten, Glühen oder Hell/Dunkel lebt (leuchtende Fassade, Glühbirne
   in Großaufnahme, dunkle Stadt-Totale, Lichtsäulen) – höchstens 1 solche Einstellung pro Kapitel. Beleuchtung natürlich und ruhig.
5. **Jede Einstellung hat eine sichtbare Handlung.** Zu jedem Bild muss die Antwort auf „Was *tut* hier jemand?“ eine Tätigkeit sein
   (läuft, greift, zeigt, stolpert, versteckt sich, wirft, umarmt …). „Man sieht die Stadt/den Raum“ reicht nicht.
6. **Einzelne Bewegungen jeder Figur:** Figuren stehen nie starr. Arme, Kopf und Körper bewegen sich mit eigenen Zeiten
   (`Fg.pose`: `armL/armR/armLz/armRz`, `kopfDreh/kopfNeig`, `neig`, `huepf`, `lauf/renn`, `sitz`), Gesicht (`ges`) wechselt passend zum Satz,
   Figuren **reagieren** (Kopf dreht sich zum Geräusch, Zusammenzucken, Hände vors Gesicht, Jubeln). Gesten zum gesprochenen Wort timen (`wz`).
7. **Hintergrundfiguren mit eigenen Tätigkeiten:** In jeder Außen- und Gruppenszene 3–8 Nebenfiguren, die etwas Eigenes tun
   (Passant geht vorbei, jemand telefoniert, Kind rennt, Nachbar gießt Blumen, Hund läuft), jede mit versetzter Phase – nichts synchron.
   Mengen: verschiedene Bewegungen (zeigen, springen, filmen, umdrehen), nicht alle gleich.
8. **Lebendige, detailreiche Hintergründe:** Requisiten, die zur Geschichte passen, belebte Straßen (Autos fahren, Vögel, Wäsche
   bewegt sich, Fernseher läuft). Räume sehen bewohnt aus.
9. **Kamera folgt der Handlung:** mitlaufen, auf die Reaktion schwenken, Schuss/Gegenschuss bei Dialogen – nicht nur langsame
   Fahrten über leere Kulissen.
10. **Prüfen:** Kontaktbogen mit **2 Bildern pro Einstellung** (Anfang und Ende) – sie müssen sich sichtbar unterscheiden (Bewegung).
    Jede Einstellung, die nur Licht/Kulisse zeigt oder in der alle starr stehen, wird neu gebaut. Zusätzlich die 1,5-s-Prüfung (#49).

### Zeit
- Zwei Läufe pro Folge (Mo/Do: Ideen, Beat-Sheet, Text, Stimme; Di/Fr: Szenen in Ruhe, Rendern, Einplanen). Keine englische Fassung mehr (#57).
  Reicht es nicht, schiebt `veroeffentlichen.py` automatisch auf den nächsten freien Donnerstag/Sonntag.

## Stand: Technik fertig (27.11.)

Alle drei Bausteine sind gebaut und getestet (Testfolge `block/quer-test` = Folge 4 im Querformat, Workflow-Lauf auf GitHub):

| Baustein | Werkzeug |
|---|---|
| Engine im Querformat | `?format=quer` bzw. `FORMAT=quer` → 1280×720, mit `SKALA=2` 2560×1440. `welt.js` (`QUER`, `W`/`H`), `folge.html` (Untertitel unten, 64 px), `folge.js` (`B.QUER`, Zähler oben, `Z_.fovQuer`), Handy/Videowand zeigen die Bildmitte. Hochformat pixelgleich (geprüft). Standbilder: `FOLGE=quer-qNN FORMAT=quer node block/mitten.cjs alle` |
| Rendern auf GitHub | Workflow „Querformat 3D rendern“ (`.github/workflows/block-quer-rendern.yml` auf `main`): 30-s-Stücke auf bis zu 20 Rechnern (ca. 6 s pro Bild → ca. 3–3,5 h für 10 min), entflackert, Release `quer-qNN` / `quer-qNN-en` |
| Stimme in großen Abschnitten | `python3 block/lang.py block/quer-qNN` (9 Zeilen pro Anfrage, 1 Versuch, ca. 17 Anfragen pro Sprache, Puck unbearbeitet), `--ton` → `ton.m4a` |

Ablauf pro Folge: `taeglich/laeufe/quer.md` (zwei Abende je Folge, Donnerstag + Sonntag veröffentlicht). `render.cjs`/`mitten.cjs` starten ihren
Webserver selbst (`block/server.cjs`). Hinweis Lautheit: Wie bei der Blockstadt bringt `lautheit.py` die Mischung ohne Begrenzer nur so weit
hoch, wie die Spitzen es erlauben (Testfolge −19 LUFS statt −14), die Stimme bleibt dabei unverändert (#41).

## Was dafür nötig war (einmalig, erledigt 27.11.)
1. **Engine im Querformat:** `block/welt.js` hat feste Maße 720×1280. Neu: Format über die Adresse (`?format=quer`) → 1280×720,
   mit `SKALA=2` gerendert 2560×1440 (wie bisher bei „quer“). Untertitel, Texttafeln und Kamera-Hilfen (`kamera.*`) auf 16:9 anpassen.
   Aufwand: etwa ein halber Tag mit Prüfen.
2. **Rendern auf GitHub statt lokal:** 10 min bei 60 fps sind 36 000 Bilder. Lokal wären das bei 1440p etwa 10–12 Stunden pro Video.
   Darum wie beim alten Querformat ein Workflow, der in 2-Minuten-Stücken parallel rendert und als Release ablegt (bis 2 GB).
   Aufwand: einige Stunden einmalig, danach ca. 1–1,5 h Renderzeit pro Video ohne Arbeit für uns.
3. **Stimme in größeren Abschnitten:** Die Blockstadt fragt Gemini in Dreiergruppen an (pro Abschnitt 1–2 Versuche). Ein langes Video
   hat etwa 150 Zeilen → 50–100 Anfragen, das ist das ganze Tageskontingent (5 Schlüssel × 10). Für lange Folgen deshalb 8–10 Zeilen
   pro Anfrage und 1 Versuch (ca. 15–20 Anfragen pro Video und Sprache). Die Stimme bleibt unbearbeitet (Issue #41).

## Aufwand pro Video
- **Geschichte:** 1350–1750 Wörter, 6–8 Kapitel wie bisher in `quer/FORMAT.md` (Hook, Wendung alle 60–90 s, Kapitel nach Zeit).
- **Szenen:** Im 3D-Stil wird jede Einstellung einzeln gebaut (Kamera, Figuren, Bewegung). Ein 10-min-Video entspricht etwa
  6–7 Blockstadt-Folgen. Neue Welten kosten am meisten (1–3 h je Welt), danach sind sie in der Bibliothek.
  Am günstigsten: die langen Geschichten spielen in Welten, die es schon gibt (Blockstadt, Vorstadt, Keller, Schattental …).
- **Realistisch:** 1 langes Video in neuer Welt ≈ 1 voller Arbeitstag, in bekannter Welt ≈ ein halber.
  Mit 2 Kurzvideos am Tag (Blockstadt + Dorf) sind **3 lange Videos pro Woche zu viel** – Vorschlag: zum Start 1 pro Woche,
  bei guten Zahlen 2.

## Englisch
- Übersetzen: wenig Aufwand (natürliches amerikanisches Englisch).
- Text im Bild (Schilder, Tafeln, Handy): Szenen bekommen eine Sprachweiche (`SPRACHE = "de" | "en"`, Texte in einer Tabelle).
  Marken und Logos bleiben gleich.
- Stimme: noch einmal 15–20 Gemini-Anfragen.
- Rendern: noch einmal komplett, weil die englische Stimme andere Längen hat und die Schnitte an der Stimme hängen.
  Das läuft aber auf GitHub ohne Arbeit für uns.
- **Insgesamt kostet Englisch etwa 25–30 % zusätzliche Arbeit** (Übersetzung, Texte im Bild, Prüfen), dazu das doppelte Kontingent.
  Wird das knapp, kommt die englische Fassung einen Tag später.

## Festgelegt (Jonathan 24.11.)
- **1920×1080 mit 30 fps** (Jonathan 29.11., Issue #49: „HD reicht, 30 fps reichen“; ersetzt 2560×1440/60 fps vom 24.11.). Workflow rendert mit `SKALA=1.5 FPS=30`.
- **Abnahme (Issue #49):** Standbilder etwa alle 1,5 s (`node block/mitten.cjs <zeiten>`), nicht nur die Mitte jeder Einstellung. Nichts steckt ineinander (Baum im Haus, Mensch in Laterne, Figur in Wand/Möbel), auch nicht während Kamerafahrten. Menschenmengen müssen sichtbar sein, nicht nur ihre Zahlen oder Rufe.
- **Takt (23.12., ersetzt Mittwoch + Samstag): 2 lange Videos pro Woche, Donnerstag 17:00 + Sonntag 9:00 (±30 min), nur Deutsch.** Läufe 21:23: Mo + Di → Donnerstag, Do + Fr → Sonntag, Mi + Sa Reserve.
  Tage nach vidIQ (deutschsprachige lange Videos): Sonntag/Samstag am stärksten, Mittwoch/Dienstag am schwächsten, Unterschied nur wenige Prozent. Auf 3 pro Woche erst, wenn zwei Folgen nacheinander nach 72 h über 5.000 Aufrufe haben und 2 Folgen Vorrat da sind.
  Grundlage (Metricool 2026, 799.718 Videos, nur Zusammenhang, kein Beweis): 2–4 lange Videos pro Woche laufen am besten, 4–7 bringen nur ca. 6 % mehr Aufrufe im Monat, über 7 sinken die Gesamtaufrufe. **Obergrenze 4 pro Woche.** 2 liegen im besten Bereich und sind in der Qualität von #56 machbar (2 Abende je Video).

## Gemini-Verbrauch (Rechnung 24.11.)
| Was | Anfragen |
|---|---|
| Blockstadt täglich (≈24 Zeilen, Dreiergruppen, 1–2 Versuche) | 8–16 |
| Dorf täglich (≈20 Zeilen) | 7–14 |
| Nische englisch täglich | 1–3 |
| **Montag–Freitag zusammen** | **16–33 pro Tag** |
| Langes Video Deutsch (≈150 Zeilen, 8–10 pro Anfrage) | 16–20 |
| Langes Video Englisch | 16–20 |

Kontingent: etwa 10 Anfragen pro Schlüssel und Tag, 5 Schlüssel ≈ 50. Die Stimme des langen Videos wird deshalb verteilt:
**(überholt seit 17.12., nur noch Deutsch, ca. 17 Anfragen am So und Mi)** Donnerstag Deutsch, Freitag Englisch (je Tag dann 32–53, im ungünstigsten Fall knapp über 50). Mit 1–2 zusätzlichen Schlüsseln
(`GEMINI_API_KEY_6`, `_7`) ist immer Luft.

## Erzähler (Jonathan 25.11.: „entscheid du“ → entschieden)
- **Ich-Erzählung mit Puck, derselbe Junge wie in der Blockstadt.** Gründe: Die langen Videos sehen aus wie die Blockstadt,
  also soll man auch dieselbe Figur und Stimme wiedererkennen (Kurzvideo → langes Video als „Spezial“). Die Vorlage-Videos
  im 3D-Stil sind fast alle Ich-Geschichten („In my town …“). Eine Du-Erzählung mit Kinderstimme würde nicht passen,
  und eine zweite Erzählstimme würde die Marke teilen.
- Damit 10 Minuten Kinderstimme nicht ermüden: kurze Sätze, alle 60–90 s eine Wendung, Figurenstimmen sparsam für andere
  Figuren (Gemini, unbearbeitet), Musik überall derselbe Song, leise (#70). Stimme nie bearbeiten (Issue #41).
- Die anderen Figuren gehören zu mir („mein Papa“, „mein bester Freund“), Hook in Sekunde 1 mit der verrückten Regel.
