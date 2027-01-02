# Lauf „Querformat lang“ im 3D-Stil (Mo–Sa 21:23, neuer Chat) – Jonathan 17.11. (Issue #37), 3D-Umstieg 24.11.

> **EIN SONG HINTER ALLEN VIDEOS, LEISE (Jonathan 30.12.: „das als Hintergrundmusik, aber leise, und das auch generell für alles, was gepostet wird“, Issue #70):** Hinter jedes neue Video (Blockstadt DE + EN, Querformat, Baugeschichten, jede Art und jedes Thema) kommt leise „In this town – Spedup“ (Xoetsy, MP3 von Jonathan). Läuft automatisch über `block/tonbib.py` (`song_datei`): Musik 18 LU unter der Stimme (bisher 12), Geräusche wie bisher, Stimme nie bearbeiten (#41). `ART`/`THEMA` wählen nur noch den Erzähler. Ersetzt die Musikwahl nach Art (#62, 16.12., 15.12.) und „Musik abwechseln“ aus #68. Ausgenommen: Song-Edits und Zitat-Videos; fertige und eingeplante Videos bleiben. Das Repo ist öffentlich: Der Song liegt nur verschlüsselt (`block/musik/song.py`), die offene MP3/WAV nie committen. Fremder Song: nach jedem YouTube-Upload auf Urheberrechts-Meldungen prüfen und Jonathan Bescheid geben; Notlösung `MUSIK=lustig`.

> **WACHSTUM: ZWÖLF MASSNAHMEN AUS DEM BERICHT „MEHR FOLLOWER“ (Jonathan 27.12.: „ja, alles umsetzen“, Issue #68):** Für alle neuen Folgen (Blockstadt DE + EN, Querformat) gilt `taeglich/wachstum.md`. Kurz: Zielgruppe offiziell Teens ab 13 und junge Erwachsene (nie „für Kinder“), „Made for kids“-Prüfung vor jedem YouTube-Upload, Serienrahmen (Ich-Erzähler als Markengesicht, nummerierte Formatnamen „Stadt-Regel #NN“ …, Look bis Ende März 2027 stabil), alle zwei Wochen ein Zweiteiler als Test (ändert #39/#45 dafür; nie „Folge mir für Teil 2“), Regel im ersten Bild und Satz + ein Teil-Moment pro Folge, Tafel zur langen Folge nur im YouTube-Schnitt (ändert die Regel vom 22.12. dafür), KI-Label Instagram an (automatisch in `posten/zernio.mjs`) / TikTok aus / YouTube aus mit Satz in der Beschreibung (ersetzt #15 „immer aus“), Ausgänge, Eskalation, Thumbnails und Musik abwechseln (gegen YouTube „inauthentic content“), Teen-Filter und neue Uhrzeiten, Messen in Follows pro 1.000 Aufrufe. Bericht: `reports/Mehr Follower für animierte Storys.md`.

> **ZURÜCK ZU 3D-FIGUREN (Jonathan 26.12.: „wir steigen wieder um von diesen 2D-Dingern auf die 3D-Dinger, passt irgendwie nicht so“):** Alle NEUEN Folgen (Blockstadt DE + EN und Querformat) wieder mit den 3D-Blockfiguren statt der gezeichneten 2D-Figuren. Ganz oben in `szene.js` `B.neuerLook({ figuren: "3d" });` (neuer Look bleibt: Licht, Schatten, natürliche Haut; Probe `block/test-3d`). Familie und Rollen wie in den Folgen bis b20 (Blockfiguren-Optionen in `block/figuren.js`), Stars (Finster, Toni, Stempel …) als 3D-Blockfiguren mit gleicher Hauptfarbe und gleichem Hauptmerkmal nachbauen. Ersetzt #59 für neue Folgen. Fertige und eingeplante Folgen (b26–b32, w01, q07) bleiben, wie sie sind. Später echte 3D-Figuren aus VRoid (`block/3D-FIGUREN.md`), sobald Jonathan sie liefert. Issue 67.

> **AKTUELLE MEMES EINBAUEN (Auftrag Jonathan 23.12.):** Regeln in `block/MEMES.md`. Vorher `python3 block/memes.py <Erscheinungstag>`: nur `frisch` benutzen, höchstens 1 Meme als kurzer Hintergrund-Gag pro Folge, höchstens 1 ganze Meme-Folge pro Woche, nie in Geschichts-Folgen. Baukasten `block/memes.js`, Liste `block/memes.json` (jede Woche neu suchen). Nie echte Personen (besonders Kinder), fremde Lieder oder fremde Figuren übernehmen.

> **EINPRÄGSAME FIGUREN, VIELE LEUTE, NEUE KULISSEN (Auftrag Jonathan 23.12.):** In jeder neuen Folge (Blockstadt + Querformat) 1–2 `STARS` und 2–5 verschiedene `LEUTE` aus `block/bibliothek-2d/stars.js` mit einem echten Grund in der Handlung einbauen, dazu möglichst ein neuer Ort. Höchstens 3 handelnde Figuren gleichzeitig (Kurzvideo), Hauptmerkmal und Farbe eines Stars nie ändern, Geschichts-Folgen nur mit Figuren, die in die Zeit passen. Übersicht: `block/KATALOG.md` → „Stars, Leute und Wesen“, Bericht: `reports/Einprägsame Figuren und Kulissen.md`.

> **2 LANGE VIDEOS PRO WOCHE: DONNERSTAG 17:00 + SONNTAG 9:00 (±30 min, nur deutscher Kanal; Jonathan 23.12. „entscheid alles du“, ersetzt Mittwoch + Samstag):**
> **Mo + Di** 21:23 bauen das Donnerstag-Video, **Do + Fr** 21:23 das Sonntag-Video (erster Abend Geschichte + Stimme, zweiter Abend Szenen, Rendern, Einplanen).
> **Mi + Sa = Reserve:** nur Angefangenes fertig machen; ist nichts offen, sofort aufhören und **keine** neue Folge beginnen.
> Wird eine Folge nicht gut genug fertig (#56), rutscht sie auf den nächsten freien Donnerstag/Sonntag. Termine: `quer/themenplan.md`.
> **Häufigkeit:** erst auf 3 pro Woche (Di dazu) erhöhen, wenn zwei Folgen nacheinander nach 72 Stunden über 5.000 Aufrufe haben **und** 2 fertige Folgen auf Vorrat liegen. Obergrenze 4, nie 2 am selben Tag.
> **Beurteilen:** eine Folge erst nach 14 Tagen bewerten (q03 lag 12 Tage still und hatte danach 75.000 Aufrufe). Nie vorher löschen oder Titel ständig wechseln.
> **Übergang:** w01 (So 27.12., `--tag 2026-12-27`) bauen die Läufe Mi 23.12. (Stimme nur, falls Gemini-Kontingent da ist), Do 24.12. und Fr 25.12., Reserve Sa 26.12.;
> q07 (Silvester!) am Mo 28.12. + Di 29.12., Reserve Mi 30.12., für **Do 31.12. vormittags** (`--tag 2026-12-31 --uhr 11:00`).
> **Neue Pflicht-Regeln aus den Zahlen vom 23.12.:** `quer/analyse/retention.md` → „Muster“ (Anfang ohne Rückblende, Steigerung vor 1:35, keine Aufzählung um 3:15, Schluss höchstens 15 s).
> **Stand q07 (Lauf Sa 26.12.):** Stimme, Szene (`block/quer-q07/szene.js`, alle 110 Einstellungen, Kontaktbogen geprüft), Tonspur (`tonspur.py` → `ton.m4a`) FERTIG.
> Rendern gestartet Sa 26.12. 21:06 UTC (Workflow-Lauf 52008679357, Release `quer-q07`). Thumbnail von Jonathan: `quer/thumbnails/q07.jpg`.
> **Lauf Mo 28.12.:** erstes Rendern geprüft (Versatz 0, Blitzer nur echte Bewegung). Bei der „Made for kids“-Prüfung (#68) fiel die Altersangabe „zwölf“ auf →
> Zeilen 1, 47, 63 auf „dreizehn“ geändert, nur diese drei neu gesprochen (Zubenelgenubi, im Zusammenhang mit den Nachbarzeilen, Spracherkennung ok, feste Verstärkung auf Nachbarpegel),
> in die fertige Stimme eingesetzt, Ton neu (`ton.m4a`, 481,2 s). Neu-Rendern gestartet Mo 28.12. abends (Release `quer-q07` wird überschrieben).
> **Lauf Di 29.12.: q07 FERTIG und eingeplant** – Release geprüft (481,1 s Bild = Ton, Versatz 0, Blitzer nur echte Bewegung, „13“ an Sekunde 11/209/279 per Spracherkennung),
> Zernio `6b3418a633d36aae3a08aba3` für **Do 31.12. 11:16** (Log ✓). **Mi 30.12. = Reserve: nichts offen → sofort aufhören.**
> **Nächster Lauf Do 31.12.:** q08 für **So 03.01.** beginnen (`quer/themenplan.md`: „jeder so groß wie sein Kontostand – mein Opa ist 2 cm“; 3D-Blockfiguren #67, Absprung-Analyse 3b, 3 Ideen + Beat-Sheet, Stimme), Fr 01.01. Szenen/Rendern/Einplanen.
> **Lauf Do 31.12.: q08 Geschichte + Stimme FERTIG** – „Zwei Zentimeter Opa“ (`block/quer-q08/plan.md`, `zeilen.py`, 102 Zeilen, Stimme 8:19 =
> 499 s, alle Erzähler-Abschnitte 121–140 Hz, Spracherkennung je Zeile ok; neue Figurenstimmen Bling = Fenrir, Kalle = Umbriel – vor dem Schnitt anhören).
> Eintrag in `quer/folgen.json` (Titel, Beschreibung mit Kommentar-Frage, `kinderpruefung`, Thumbnail-Text). vidIQ hatte nur 4 Credits → keine neue Kurve.
> **Nächster Lauf Fr 01.01.:** q08 Szenen (`block/quer-q08/szene.js`, 3D-Blockfiguren `B.neuerLook({ figuren: "3d" })`, Riesen Papa/Opa/Bling über der Stadt,
> Opas Werkstatt mit Streichholzschachtel neu bauen, Pflicht-Einstellungen Z0/Z8 + Z31 = Thumbnail), Kontaktbogen, `tonspur.py`, Ton, Rendern, Einplanen
> `--tag 2027-01-03`. Thumbnail: `quer/thumbnails/q08.jpg` → `block/quer-q08/thumbnail.jpg`. Schafft der Freitag es nicht: Sa 02.01. Reserve, sonst Do 07.01.
> **Lauf Fr 01.01.: q08 FERTIG und eingeplant** – Szenen (`block/quer-q08/szene.js`, 102 Einstellungen, 3D-Blockfiguren, Opas Werkstatt, Riesen über der Stadt, Kontaktbogen 3× geprüft),
> Tonspur/Ton (Song 18 LU unter der Stimme, −15,8 LUFS), eigenes 3D-Split-Thumbnail `quer/thumbnails/q08_eigen.jpg` (ich weinend mit Opa auf der Hand | Papa riesig zwinkert),
> neue Gesichter `zwinkern`/`grinsen` in `block/figuren.js`. Render-Lauf 53198863901: 500,7 s Bild = Ton, Versatz 0, Blitzer nur schnelles Schrumpfen/Kamerafahrt.
> Zernio `6b384706178a1c82690432aa` für **So 03.01. 08:48** (Log ✓). Nach dem Upload YouTube auf Urheberrechts-Meldung zum Song prüfen (#70). **Sa 02.01. = Reserve: nichts offen → sofort aufhören.**
> **Nächster Lauf Mo 04.01.:** q09 für **Do 07.01.** (`quer/themenplan.md`: „zahlt man mit Komplimenten – mein Opa ist der ärmste Mann der Welt“), Di 05.01. Szenen/Rendern/Einplanen.
> `folgen.json` q07 hat schon `kinderpruefung`, KI-Satz; „Weiterschauen“ hängt das Skript selbst an.
> Neu in q07: Rathausplatz-Kulisse (Losrad statt Brunnen, Rathaus mit Säulen/Fahnenmast/Dach-Leinwand, roter Teppich), hohler Bus „RAUS“ (man sieht Fahrer und Fahrgäste),
> Feuerwerk (reine Funktion von t), Leinwand mit gezeichnetem Gesicht (`F2.zeichneFigur`, die Live-Kamera zeigt keine 2D-Figuren!), Toast-Flug, Goldkette (Gold leicht leuchtend, sonst schwarz bei Nacht).
> In die Beschreibung immer „Weiterschauen:“ mit dem Link zur stärksten Folge (zurzeit q03: https://youtu.be/Qm7N0_U6aAE).
> Dazu ab q08 eine offene Frage zur Folge als Kommentar-Anlass (z. B. „Was hättest du an meiner Stelle gemacht?“), nicht im Video sprechen (Jonathan 27.12.).

> *(erledigt: w01 ist für So 27.12. eingeplant)* **WISSENSCHAFTS-TEST w01 „Zeitreise“ (Jonathan 21.12.):** Der nächste Querformat-Lauf baut `block/quer-w01` nach der fertigen Storyline `block/quer-w01/plan.md` (2D-Figuren + Comic-Look `B.Fg.comic()`, Stimme Zubenelgenubi, ca. 8:00) und plant sie für **Sonntag 27.12.2026** ein (`--tag 2026-12-27`, 9:00 ±30). Thumbnail kommt von Jonathan (ChatGPT) → `quer/thumbnails/w01.jpg`. Danach weiter mit `quer/themenplan.md` (q07 …).

> **NEUE ERZÄHLERSTIMME ZUBENELGENUBI (Jonathan 20.12., Issue #60):** In allen neuen Folgen (Blockstadt DE + EN, Querformat) spricht der Erzähler („ich“, cooler Junge) Gemini „Zubenelgenubi“ (lässig, verschmitzt, schnell, Ziel 130 Hz ± 1,5 HT, nur Auswahl, nie bearbeiten #41) statt Puck – automatisch in `block/stimme.py`. Ersetzt #47 für neue Folgen; alte Blockfiguren-Folgen behalten Puck (`ERZAEHLER=puck`). Geschichts-Folgen weiter Orus, Figurenstimmen unverändert.

> **2D-FIGUREN IN DER 3D-WELT FÜR ALLE NEUEN FOLGEN (Jonathan 20.12., Issue #59):** Ab jetzt keine Blockfiguren mehr in neuen Folgen (Blockstadt DE + EN und Querformat 3D), sondern die gezeichneten Rundkopf-Figuren aus `block/figuren2d.js` in der gewohnten 3D-Welt: ganz oben in `szene.js` `B.Fg.zweiD();`, Familie aus `block/bibliothek-2d/figuren.js` (ich, Opa, Mama, Papa, Bruder, Oma), Stadtrollen aus `block/bibliothek-2d/rollen.js`, ~33 Gesichtsausdrücke (`ges`), Handgesten, Comic-Symbole, 2D-Menge automatisch. Übersicht/Prüfung: `node block/bibliothek-2d/blatt.cjs gesichter|figuren|rollen`. Thumbnails müssen dieselben 2D-Figuren zeigen. Fertige/eingeplante Videos (bis q06) bleiben, wie sie sind.

> **ABSPRUNG-ANALYSE, LIKE/ABO FRÜH, NÄCHSTE FOLGE MITTWOCH (Jonathan 17.12., Issue #58):** vor dem Beat-Sheet Schritt 3b (wann verlassen die Leute im Schnitt das Video → kurz davor etwas Spannendes). Früh im Video (nach dem Hook, ca. 25–45 s) ein Satz: Liken und Abonnieren unterstützt mich sehr und kostet euch nichts. q05 erscheint am **Mittwoch 23.12.** (`--tag 2026-12-23`).

> **QUERFORMAT NUR NOCH AUF DEUTSCH (Jonathan 17.12., Issue #57):** keine englischen langen Videos mehr (kein `zeilen_en.json`, keine englische Stimme, kein Release `-en`, kein `--en`). Englisch gibt es nur noch als Shorts (Blockstadt EN). Der frühere Freitag-Teil wird für die deutschen Szenen genutzt (#56).

> **VIEL MEHR AUFWAND, SPANNENDERE STORYS, WIRKUNG STATT LICHT (Jonathan 17.12., Issue #56):** vor Schritt 4 und 6 `quer/FORMAT-3D.md` → „Spannung und Wirkung“ lesen und abhaken: 3 Ideen + Beat-Sheet, hoher Einsatz, Gegenspieler, Cliffhanger je Kapitel; im Bild Handlung, Einzelbewegungen, Hintergrundfiguren mit eigenen Tätigkeiten statt Leucht-Effekten. Der A-Teil darf zwei Läufe dauern.

> **KEIN HORROR MEHR – NUR NOCH BLOCKSTADT (DE + EN) UND QUERFORMAT 3D (Jonathan 15.12., Issue #54):** Horror-Videos werden komplett eingestellt (Dorf/„Grusel“, Horrorfiguren, Jumpscares, auch als Thema einer Blockstadt- oder Querformat-Folge). Es bleiben nur: die tägliche Blockstadt-Folge auf Deutsch und Englisch im jetzigen Stil (#45–#53) und das lange Querformat 3D. Die Horror-Bibliothek (`block/horror*.js`, `jumpscare.js`) bleibt nur im Code liegen, wird aber nicht mehr benutzt.

> **3D-TECHNIK FERTIG (27.11.):** Die langen Querformat-Videos laufen komplett im 3D-Stil der Blockstadt (`quer/FORMAT-3D.md`).
> Der alte Stil (`render.mjs`, `taeglich/episoden/quer-qNN.txt`, Workflow `quer-rendern.yml`) wird für neue Folgen **nicht mehr** benutzt.
> **2 lange Videos pro Woche, Donnerstag + Sonntag, nur Deutsch.** **Erster Abend (Mo/Do):** 3 Ideen, Beat-Sheet, Geschichte, Stimme.
> **Zweiter Abend (Di/Fr):** Szenen mit Bewegung und Hintergrundfiguren, Standbilder, Ton, Rendern, Thumbnail, Einplanen (#56, #57).

Arbeite selbstständig und ohne Rückfragen, auf Deutsch. Qualität vor Quantität (#30). Verbindlich: `quer/FORMAT-3D.md`,
`quer/FORMAT.md` (Geschichte: Hook, Wendungen, Kapitel), `block/README.md` + `block/KATALOG.md` (Bibliothek, Regeln), Plan `quer/folgen.json`.

## Welcher Tag?

1. **Repo vorbereiten:** `cd /home/user/animierte-serie && git fetch origin taeglich main && git checkout -B taeglich origin/taeglich`,
   dann `pip install -q -r requirements.txt && npm ci --ignore-scripts --no-audit --no-fund && (cd block && npm ci --ignore-scripts --no-audit --no-fund)`.
2. **Regeln lesen:** offene Issues mit Label `dringlich` (vor allem #37, #41, #42, #44, #45, #46), `quer/FORMAT-3D.md`.
3. **Stand in `quer/folgen.json`** (erste Folge ohne `veroeffentlicht.de`; `veroeffentlicht.en` gibt es nicht mehr, #57):
   - Folge hat noch keine Stimme (`block/quer-qNN/plan_final.json`) → Schritte 4–5 (erster Abend: So/Mi; freitags keine neue Folge beginnen).
   - Stimme da, Video fehlt → Schritte 6–11 (zweiter Abend: Mo/Do).
   - Angefangenes (Szene da, Stimme/Video fehlt) wird zuerst fertig gemacht, egal welcher Tag.

## Ablauf (So/Mi: Schritte 3b–5, Mo/Do: Schritte 6–11)

3b. **Absprung-Analyse (Pflicht vor dem Beat-Sheet, #58):** Für alle bisherigen deutschen Querformat-Folgen die Zuschauerbindung holen:
   Ø Wiedergabedauer (s und %) und die Stellen, an denen die Kurve am stärksten fällt. Quellen der Reihe nach:
   (1) Screenshots aus YouTube Studio → „Zuschauerbindung“, falls Jonathan welche geschickt hat (`quer/analyse/bilder/`);
   (2) vidIQ `vidiq_channel_analytics` (seit 18.12. mit `storys4youytube` verbunden, Abruf genau wie in `quer/analyse/retention.md` →
       „Datenquelle“; je Folge 5 Credits, erst `vidiq_balance`, nur Folgen ab ca. 1.000 Aufrufen, schon ausgewertete nicht neu holen);
   (3) sonst Zernio-Zahlen (`posten/analyse.json` auf `main`) und die eigene Struktur der alten Folgen (ruhige Stellen, Kapitelwechsel).
   Zu jeder Absprungstelle notieren, was dort im Video passiert (Zeile aus `plan_final.json`). Ergebnis in `quer/analyse/retention.md`
   (Tabelle je Folge + Muster). **Im Beat-Sheet liegt 5–15 s vor jeder typischen Absprungstelle (Sekunde und Prozent der Länge) eine
   Steigerung:** Wendung, Gefahr, Enthüllung oder offene Frage. Die ersten 30 s sind immer eine solche Stelle.

4. **Geschichte** (`block/quer-qNN/zeilen.py`, vorher 3 Ideen + Beat-Sheet `plan.md` nach #56): Ich-Erzählung mit dem Blockstadt-Jungen (Puck), **„In meiner Stadt …“ mit einer verrückten
   Regel** (Issue #45/#46), nur länger und mit mehr Wendungen. Regel noch nie benutzt (Liste in `taeglich/laeufe/blockstadt.md` →
   „Benutzte Regeln“ und `quer/folgen.json`), am besten in **Welten, die es schon gibt** (Blockstadt, Buntdorf, Vorstadt, Keller,
   Stube, Küche, Schule …, siehe `block/KATALOG.md`). Aufbau nach `quer/FORMAT.md`: Hook mit der Regel in Sekunde 1, Versprechen in 20 s,
   alle 60–90 s eine Wendung, 6–8 Kapitel nach Zeit, Familie („mein Papa“, „meine Oma“), kurze Sätze, kein Aufruf am Ende.
   1350–1750 Wörter, ca. 130–170 Zeilen. **Like/Abo-Satz (#58):** relativ am Anfang, direkt nach Hook und Versprechen (ca. 25–45 s,
   vor dem ersten Kapitel), von Puck gesprochen, kurz und ehrlich, z. B. „Und wenn dir die Geschichte gefällt: Ein Like und ein Abo
   unterstützen mich wirklich sehr – und kosten dich nichts.“ Danach sofort zurück in die Spannung (offene Frage). Am Ende kein Aufruf.
   Format:
   ```python
   Z = [("In meiner Stadt …", "spannung"), …]        # (Text, Stimmung für tonbib.musik)
   EXTRA = {12: 0.3, …}                               # Spannungspausen (höchstens 0,45 s)
   KAPITEL = [(0, "Tag 1"), (24, "Tag 2"), …]         # (erste Zeile, Name) → YouTube-Kapitel
   KAPITEL_EN = [(0, "Day 1"), …]
   ```
   In `quer/folgen.json` `titel`, `beschreibung`, `tags`, `welt`, `regel` eintragen (Titel nach Vorlage, Marken erlaubt #42).
5. **Stimme DE:** `python3 block/lang.py block/quer-qNN` (Gemini „Puck“, 9 Zeilen pro Anfrage, 1 Versuch, unbearbeitet #41).
   Aussetzer/Versprecher prüfen (Wortzahl je Zeile in `plan_final.json` gegen den Text): betroffene Zeile leicht umformulieren und nur
   diesen Abschnitt neu anfragen. Pausen ändern ohne Gemini: `--nur-zusammen`.
6. **Szenen** (`block/quer-qNN/szene.js`, Gerüst wie `block/vorrat-*/szene.js`): jede Zeile mindestens eine eigene Einstellung,
   Kamerafahrten mit `B.kamera.*`, Figuren mit `struktur: true`, Text im Bild immer `B.T({ de: "…", en: "…" })`. Im Querformat sieht man
   seitlich mehr: Kulissen links/rechts füllen, Figuren nicht am Rand abschneiden, Kamera eher etwas weiter weg. Realistisch (#46):
   nichts steckt ineinander, nichts ragt durch Wände/Möbel, alles steht auf dem Boden. Kein Wackeln, kein Flackern.
7. **Standbilder** (2 Bilder pro Einstellung, Bewegung sichtbar, kein reines Licht-Bild – #56): `cd block && FOLGE=quer-qNN FORMAT=quer node mitten.cjs alle`, Kontaktbogen ansehen (16:9): nichts abgeschnitten,
   Untertitel lesbar, erstes Bild stark und hell, nichts ineinander. Korrigieren, bis jede Einstellung sauber ist.
8. **Ton DE:** optional `block/quer-qNN/tonspur.py` mit Geräuschen (Vorlage `block/folge-04/tonspur.py`), dann
   `python3 block/lang.py block/quer-qNN --ton` → `ton.m4a` (fester Hintergrundsound #44, Stimme 12 LU darüber, ohne Begrenzer).
9. **Sichern und rendern:** committen (`[skip ci]`, ohne `stimme.wav`/`mix*.wav`) und pushen, dann Workflow „Querformat 3D rendern“
   starten: `gh api -X POST repos/jonathanb-bot/animierte-serie/actions/workflows/block-quer-rendern.yml/dispatches -f ref=main
   -f 'inputs[folge]=quer-qNN' -f 'inputs[sprache]=de'`. Dauer ca. 3–3,5 h (20 Rechner × 30 s). Nicht dauernd nachsehen.
   Fertig, wenn das Release `quer-qNN` die mp4 hat.
10. **Ansehen:** erst `python3 block/blitzer.py <Video>` (findet aufblitzende Einzelbilder) und `python3 block/versatz.py <Video> quer-qNN` (Bild und Ton gleich? q03–q06 liefen bis 1 s auseinander), dann 6 Bilder ziehen (Anfang, 4 Stichproben, Ende) und ansehen, Ton/Bild-Länge im `info.txt` des Release.
10b. **Thumbnail (Pflicht, Jonathan 16.12.: „immer bei den langen Videos ein Thumbnail, interessant, spannend, passend“):**
    **Packaging-Prüfliste (Jonathan 24.12., TikTok-Analyse `reports/Packaging – Titel und Thumbnail (TikTok-Analyse 24.12.).md`):**
    Titel und Thumbnail zuerst planen, beides muss zusammenpassen (am Bild erraten können, worum es geht) · vorher die erfolgreichste
    Folge des Kanals ansehen und deren Idee/Aufbau weiterführen · zwei Hauptfiguren als Gegenpole im Split (warm ↔ kalt), Trennlinie
    genau in der Mitte, jede Hälfte rein · Hauptfiguren riesig (70–90 % der Bildhöhe ihrer Hälfte), beide gleich stark, kein leerer
    Himmel/Boden/Wasser · übertreiben (Handy!) · Text ergänzt den Titel, wiederholt ihn nicht · keine billig/veraltet wirkenden Figuren.
    Kommt das Thumbnail von ChatGPT: `quer/thumbnails/PROMPT-chatgpt.md` (Figuren dort als hochwertige 3D-Figuren). Eigenes Thumbnail im
    Split-Format: zwei Rohbilder mit `thumbnail.cjs`, dann `python3 thumbnail.py --split links.png rechts.png ziel.jpg "LINKS" "RECHTS"
    --fokus x,y x,y --zoom 1.6 [--rot links] [--gruen rechts] [--pfeil x,y]`.
    Aus dem Kontaktbogen (7.) das spannendste Bild wählen: großes, klares Motiv (unmögliches Ding, große Menge, Gesicht mit Gefühl),
    hell genug, nicht schon in den ersten Sekunden verraten, was die Pointe ist. Dann
    `cd block && FOLGE=quer-qNN FORMAT=quer node thumbnail.cjs <Sekunde>` (3D-Bild ohne Untertitel/Karten → `quer-qNN/thumb_roh/`) und
    `python3 thumbnail.py quer-qNN/thumb_roh/<Sekunde>.png quer-qNN/thumbnail.jpg "ZEILE 1" "ZEILE 2" [--links] [--pfeil x,y]`.
    Text: höchstens 5 Wörter, Zahl/Uhrzeit oder das Unmögliche aus der Geschichte, nicht den Titel wiederholen, Neugier wecken
    (z. B. „22:00 UHR“ / „NUR WIR“). Text auf die Seite, auf der das Motiv nicht ist (`--links`). Ansehen, ob der Text lesbar ist und nichts
    Wichtiges verdeckt. Ohne Thumbnail
    plant `quer/veroeffentlichen.py` nicht ein (es lädt es nach `youtube-upload/quer-thumbs/` und Zernio setzt es als YouTube-Cover).
11. **Veröffentlichen:** `TAEGLICH_TRAILER=<Attributionszeilen> python quer/veroeffentlichen.py qNN [--tag JJJJ-MM-TT]` (Standard nächster
    freier Donnerstag 17:00 oder Sonntag 9:00, ±30 min; steht in `quer/folgen.json` bei der Folge `termin`, dann `--tag <termin>` – q05: Mittwoch 2026-12-23),
    Workflow „Posts einplanen“ abwarten, Log auf ✓ prüfen. In `quer/folgen.json` `veroeffentlicht.de` mit Post-ID und Zeit eintragen.

## Abschluss (jeder Lauf)

17. **Sichern:** committen und pushen, in Issue #37 den Stand ergänzen (Fußzeile „Generated by Claude Code“).
18. **Bescheid geben:** PushNotification, eine Zeile: Titel, Termin, Länge (bzw. was noch fehlt).

Reicht die Zeit oder das Gemini-Kontingent nicht: Fertiges sichern, nichts halb posten. Der nächste Lauf macht weiter (Schritt 3).
Wird es nicht rechtzeitig fertig, nimmt `veroeffentlichen.py` automatisch den nächsten freien Donnerstag oder Sonntag.
