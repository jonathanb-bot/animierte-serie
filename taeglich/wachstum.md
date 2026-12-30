# Wachstum: die zwölf Maßnahmen aus dem Bericht „Mehr Follower für animierte Storys“ (Jonathan 27.12.: „ja, alles umsetzen“)

Grundlage: `reports/Mehr Follower für animierte Storys.md` (Notizen in `research_notes/Mehr Follower für animierte Storys/`), Issue #68.
Kernaussage: mehr Follows aus den Aufrufen machen, die wir schon haben – nicht mehr Videos. Gilt für alle **neuen** Folgen (Blockstadt DE + EN, Querformat).
Schon eingeplante Posts bleiben, wie sie sind.

## 1. Zielgruppe: Teens ab 13 und junge Erwachsene (statt „9–16“)
- Offizielle Zielgruppe überall: **Teens ab 13 und junge Erwachsene.** Nie „für Kinder“, „Kids“, „Kinderserie“ in Bio, Titel, Beschreibung oder Hashtags.
- Themen und Humor auf Teen-Niveau (Schule, Geld, Eltern, Freunde, Games als Gag). Der Ich-Erzähler darf wie 13–14 wirken; eine Altersangabe unter 13 im Text vermeiden.
- Grund: Unter 13-Jährige dürfen TikTok/Instagram nicht nutzen; YouTube wertet „gemischtes Publikum“ als „made for kids“ (dann keine Kommentare, Glocke, Endbildschirme, Playlist-Speichern).

## 2. „Made for kids“-Prüfung vor jedem YouTube-Upload
Vor dem Einplanen jeder Folge (Kurz + lang) diese Fragen beantworten und das Ergebnis in `verlauf.json` → `kinderpruefung` (Blockstadt) bzw. `quer/folgen.json` → `kinderpruefung` eintragen:
1. Richtet sich die Folge erkennbar vor allem an unter 13-Jährige (Sprache, Thema, Spielzeug, Kinderlieder, Lern-/Vorschulinhalt)?
2. Steht irgendwo „für Kinder“ oder eine Altersangabe unter 13?
3. Sind Spielemarken der Kern der Folge (statt Gag)?
Ist eine Antwort „ja“: umschreiben, sonst die Folge einzeln als „für Kinder“ markieren oder nicht posten. Ergebnis kurz notieren: `"kinderpruefung": "13+ ok"`.
Spielemarken (#42) eher als Gag als als Kern. **Jonathan:** einmal rechtlich prüfen lassen (Haftung, FTC-Fall Disney 2025: 10 Mio. $).

## 3. Serienrahmen
- **Ich-Erzähler = Markengesicht:** gleiches Aussehen in jeder Folge, im ersten Bild und auf dem Profilbild aller sechs Konten (DE/EN × TikTok, Instagram, YouTube).
- **Nummerierte Formatnamen** in Titel/Beschreibung und auf der ersten Tafel: „Stadt-Regel #NN“ (In meiner Stadt …), „Was wäre wenn #NN“, „Geschichte #NN“ (EN: „Town Rule #NN“, „What If #NN“, „History #NN“). Zähler je Format in `verlauf.json` → `formatnummer`.
- Plattform-Serienfunktionen nutzen, sobald verfügbar: Instagram „Series“ (Test), YouTube-Serien-Playlists (je Format eine Playlist, lange Folgen in eine Serien-Playlist), TikTok-Playlists (ab ca. 10.000 Followern).
- **Look und Figuren mindestens bis Ende März 2027 stabil** (3D-Blockfiguren, Issue #67). Kein weiterer Stilwechsel.

## 4. Test: Zweiteiler alle zwei Wochen (ändert #39/#45 für diesen Test)
- Alle zwei Wochen darf eine Blockstadt-Geschichte als **Zweiteiler** laufen (Teil 1 endet mit einer echten Frage, Teil 2 am nächsten Tag) **oder** ein Gegenspieler kehrt über mehrere Folgen zurück. Jede Folge muss trotzdem für sich verständlich sein.
- Cliffhanger ja, **Follow-Köder nein**: nie „Folge mir für Teil 2“ / „Follow for part 2“ (TikTok-Regel seit 24.09.2026). Kein „Fortsetzung folgt“ (#11).
- Erster Zweiteiler: zwei Wochen nach b33. Messen wie Punkt 12; nach 4 Zweiteilern auswerten.

## 5. Profil als Landeseite (Jonathan, in den Apps)
- Bio in einem Satz mit dem täglichen Versprechen (Vorschläge unten).
- Drei Folgen mit der **höchsten Follow-Quote** anpinnen (TikTok, Instagram), nicht die mit den meisten Aufrufen. Liste liefert die Wochenanalyse.
- YouTube: Kanaltrailer für Nicht-Abonnenten = die stärkste lange Folge (zurzeit q03).
- **Bio-Vorschläge:**
  - DE: „Jeden Tag eine neue verrückte Regel in meiner Stadt – und was dabei schiefgeht. 🏙️“
  - EN: „A new crazy rule in my town every day – and everything that goes wrong. 🏙️“

## 6. Erste Sekunde + Moment zum Weiterschicken, Trial Reels
- Die Regel der Folge **im ersten Bild sichtbar und im ersten Satz hörbar** (Drehbuch-Prüfung achtet schon auf Satz 1 ≤ 12 Wörter).
- Pro Folge ein Moment, den man Freunden schickt (absurdes Bild, Satz zum Zitieren) – in `HANDLUNG` als `"teilmoment": Zeile`.
- **Trial Reels (Instagram):** bei Folgen mit unsicherem Anfang 2 Varianten mit anderem ersten Bild oder erstem Satz (neue, unbearbeitete Stimmaufnahme, #41) als Trial posten, automatische Freigabe an Follower **aus**. Zernio-Feld `trialParams` (Instagram). Sieger nach Sends/Reichweite nach 24 h.

## 7. Brücke zu den langen Folgen (ändert die Regel vom 22.12. nur für den YouTube-Schnitt)
- Hat eine Kurzfolge ein passendes langes Video (gleiche Welt/Figuren/Thema), bekommt **nur der YouTube-Schnitt** (`bNNk`) in den letzten 3 s eine Tafel „Ganze Geschichte: <kurzer Titel> ▶“ (EN-Kanal nur, falls es dort ein langes Video gibt – zurzeit nein).
- **Jonathan / Studio:** bei diesen Shorts „Ähnliches Video“ (Related video) auf die lange Folge setzen (geht nur in YouTube Studio).
- Lange Folgen lösen das Versprechen des Shorts in den ersten 5–10 s ein. Bei jeder langen Folge „Test & Compare“ mit 2–3 Thumbnails/Titeln nutzen, falls verfügbar (Jonathan in Studio).

## 8. KI-Label je Plattform (ersetzt „KI-Haken immer aus“, #15)
- **Instagram: an** – automatisch in `posten/zernio.mjs` (`isAiGenerated: true`, seit 27.12.).
- **TikTok: aus** (bewusst entschieden): stilisierte Animation, generische Vorlese-Stimme, keine realen Personen – laut TikTok nur „realistische“ KI-Inhalte kennzeichnungspflichtig; das Label würde den Regler „weniger KI-Inhalte“ treffen.
- **YouTube: aus**, dafür in jede Beschreibung (DE/EN) der Satz „Animation und Stimme mit Computer- und KI-Unterstützung erstellt.“ / „Animated and voiced with computer and AI assistance.“
- **Überall an**, sobald eine reale Person (Stimme/Abbild), ein realistisches KI-Bild oder Material mit C2PA-Daten vorkommt.

## 9. Kein Schablonen-Eindruck (YouTube „inauthentic content“)
- **Ausgänge streuen:** in `verlauf.json` → `ausgang` eintragen (sieg / niederlage / gegner_faellt / offen / doppelte_wendung). Nie dreimal hintereinander derselbe Ausgang.
- **Eskalation** ich → Familie → Stadt → Welt (#48) nicht jedes Mal gleich staffeln (auch mal nur Familie, oder von der Welt rückwärts).
- **Thumbnails** innerhalb der Split-Regel (#66) jedes Mal anders aufbauen (Seiten, Farben, Gegenstände, Text).
- **Musik:** *(ersetzt am 30.12., #70)* Jonathan will überall denselben Song („In this town“), leise. Abwechslung kommt aus Ausgängen, Eskalation und Thumbnails.
- **Redaktionelle Prüfung festhalten:** `verlauf.json` → `geprueft_von` (wer Drehbuch und Endkontrolle verantwortet; „Claude + Endkontrolle“, nach Freigabe „Jonathan“). Stützt Einsprüche und erfüllt AI Act Art. 50 (v. a. Geschichtsfolgen).

## 10. Teen-Filter und Uhrzeiten
- Keine Kraftausdrücke, keine nachahmbaren Stunts; Gefahr immer erkennbar Fantasie; Krieg ohne Gewalt im Bild.
- **Neue Uhrzeiten (Berlin, ±30 min) ab Folgen, die ab 28.12. eingeplant werden:**
  - DE: TikTok 19:00 (unverändert, vor 21 Uhr), YouTube unverändert (Mo–Fr 13:30, Sa/So 11:00).
  - DE Instagram **Test 12:00 gegen 17:00**: Woche 28.12.–03.01. **17:00**, 04.–10.01. **12:00**, 11.–17.01. **17:00**; danach den Sieger (Follows pro 1.000 erreichte Konten) behalten.
  - EN (zielt auf US-Nachmittag/Abend, vor der US-Push-Sperre 21 Uhr): Instagram **23:00**, YouTube **22:00**, TikTok **00:30** (nächster Tag).
  - Einmal im Monat die Publikumsländer in TikTok Studio / Instagram-Statistik ansehen. Ist das englische Publikum überwiegend UK/EU, die EN-Zeiten auf 19:00–20:30 Berlin vorziehen.

## 11. Sprachen
- DE und EN bleiben getrennte Konten (#57 bleibt). Englische Konten mit englischer App- und Kontosprache betreiben (Jonathan prüfen).
- **Automatisches Dubbing** der deutschen langen Folgen in YouTube Studio bewusst wählen: **aus** (automatische Tonspuren halten Zuschauer deutlich kürzer; Jonathan in Studio → Einstellungen → Upload-Standards → Automatisches Dubbing).
- Erstes Bild der DE- und EN-Fassung leicht unterscheiden (andere Kameraposition oder Tafel), monatlich den „Kontostatus“ beider Instagram-Konten ansehen.

## 12. Messen
- Hauptzahl: **Follows bzw. Abos pro 1.000 Aufrufe** je Folge, Format und Plattform, verglichen mit dem eigenen Median der letzten 30 Tage.
- Bewerten: Instagram nach 24 h, TikTok nach 3–7 Tagen, lange Folgen nach 14 Tagen. Über ein Format erst nach 10 Folgen urteilen.
- Getrennt messen: Geschichtsformat (eigener Erzähler Orus) gegen die anderen beiden. Liegt es nach 10 Folgen deutlich darunter (unter 70 % des Medians), Geschichte künftig von bekannten Figuren einrahmen lassen (Opa als Zeitzeuge) – entschieden von Jonathan am 27.12., greift automatisch.
- Umsetzung in der Wochenanalyse (`taeglich/laeufe/wochenanalyse.md`) und im Skill `serien-analytics`.

## Nicht machen
Gekaufte Follower, Follow-for-Follow, Like-Gruppen, Gewinnspiele mit Minderjährigen, Werbung als Wachstumsmotor, Ländereinstellung „USA“, neuer Kanal gegen „View Jail“.
Günstige Ergänzung: **ein Crossover pro Monat** mit einem ähnlichen Animations-/Story-Kanal über YouTube „Collaborations“ oder einen Instagram-Collab (Partner suchen: ähnlicher Stil, engagiertes Publikum).
