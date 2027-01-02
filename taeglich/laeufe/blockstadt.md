# Lauf „Blockstadt“: täglich 1 eigenständige Folge (abwechselnd „Was wäre, wenn du …“ und „In meiner Stadt …“, keine Geschichte mehr seit 31.12.; 07:07, neuer Chat)

> **EIN SONG HINTER ALLEN VIDEOS, LEISE (Jonathan 30.12.: „das als Hintergrundmusik, aber leise, und das auch generell für alles, was gepostet wird“, Issue #70):** Hinter jedes neue Video (Blockstadt DE + EN, Querformat, Baugeschichten, jede Art und jedes Thema) kommt leise „In this town – Spedup“ (Xoetsy, MP3 von Jonathan). Läuft automatisch über `block/tonbib.py` (`song_datei`): Musik 18 LU unter der Stimme (bisher 12), Geräusche wie bisher, Stimme nie bearbeiten (#41). `ART`/`THEMA` wählen nur noch den Erzähler. Ersetzt die Musikwahl nach Art (#62, 16.12., 15.12.) und „Musik abwechseln“ aus #68. Ausgenommen: Song-Edits und Zitat-Videos; fertige und eingeplante Videos bleiben. Das Repo ist öffentlich: Der Song liegt nur verschlüsselt (`block/musik/song.py`), die offene MP3/WAV nie committen. Fremder Song: nach jedem YouTube-Upload auf Urheberrechts-Meldungen prüfen und Jonathan Bescheid geben; Notlösung `MUSIK=lustig`.

> **WACHSTUM: ZWÖLF MASSNAHMEN AUS DEM BERICHT „MEHR FOLLOWER“ (Jonathan 27.12.: „ja, alles umsetzen“, Issue #68):** Für alle neuen Folgen (Blockstadt DE + EN, Querformat) gilt `taeglich/wachstum.md`. Kurz: Zielgruppe offiziell Teens ab 13 und junge Erwachsene (nie „für Kinder“), „Made for kids“-Prüfung vor jedem YouTube-Upload, Serienrahmen (Ich-Erzähler als Markengesicht, nummerierte Formatnamen „Stadt-Regel #NN“ …, Look bis Ende März 2027 stabil), alle zwei Wochen ein Zweiteiler als Test (ändert #39/#45 dafür; nie „Folge mir für Teil 2“), Regel im ersten Bild und Satz + ein Teil-Moment pro Folge, Tafel zur langen Folge nur im YouTube-Schnitt (ändert die Regel vom 22.12. dafür), KI-Label Instagram an (automatisch in `posten/zernio.mjs`) / TikTok aus / YouTube aus mit Satz in der Beschreibung (ersetzt #15 „immer aus“), Ausgänge, Eskalation, Thumbnails und Musik abwechseln (gegen YouTube „inauthentic content“), Teen-Filter und neue Uhrzeiten, Messen in Follows pro 1.000 Aufrufe. Bericht: `reports/Mehr Follower für animierte Storys.md`.

> **ZURÜCK ZU 3D-FIGUREN (Jonathan 26.12.: „wir steigen wieder um von diesen 2D-Dingern auf die 3D-Dinger, passt irgendwie nicht so“):** Alle NEUEN Folgen (Blockstadt DE + EN und Querformat) wieder mit den 3D-Blockfiguren statt der gezeichneten 2D-Figuren. Ganz oben in `szene.js` `B.neuerLook({ figuren: "3d" });` (neuer Look bleibt: Licht, Schatten, natürliche Haut; Probe `block/test-3d`). Familie und Rollen wie in den Folgen bis b20 (Blockfiguren-Optionen in `block/figuren.js`), Stars (Finster, Toni, Stempel …) als 3D-Blockfiguren mit gleicher Hauptfarbe und gleichem Hauptmerkmal nachbauen. Ersetzt #59 für neue Folgen. Fertige und eingeplante Folgen (b26–b32, w01, q07) bleiben, wie sie sind. Später echte 3D-Figuren aus VRoid (`block/3D-FIGUREN.md`), sobald Jonathan sie liefert. Issue 67.

> **AKTUELLE MEMES EINBAUEN (Auftrag Jonathan 23.12.):** Regeln in `block/MEMES.md`. Vorher `python3 block/memes.py <Erscheinungstag>`: nur `frisch` benutzen, höchstens 1 Meme als kurzer Hintergrund-Gag pro Folge, höchstens 1 ganze Meme-Folge pro Woche, nie in Geschichts-Folgen. Baukasten `block/memes.js`, Liste `block/memes.json` (jede Woche neu suchen). Nie echte Personen (besonders Kinder), fremde Lieder oder fremde Figuren übernehmen.

> **EINPRÄGSAME FIGUREN, VIELE LEUTE, NEUE KULISSEN (Auftrag Jonathan 23.12.):** In jeder neuen Folge (Blockstadt + Querformat) 1–2 `STARS` und 2–5 verschiedene `LEUTE` aus `block/bibliothek-2d/stars.js` mit einem echten Grund in der Handlung einbauen, dazu möglichst ein neuer Ort. Höchstens 3 handelnde Figuren gleichzeitig (Kurzvideo), Hauptmerkmal und Farbe eines Stars nie ändern, Geschichts-Folgen nur mit Figuren, die in die Zeit passen. Übersicht: `block/KATALOG.md` → „Stars, Leute und Wesen“, Bericht: `reports/Einprägsame Figuren und Kulissen.md`.

> **MUSIK UND ERZÄHLER NACH ART DES VIDEOS** *(Musik-Teil ersetzt am 30.12., #70)* **(Auftrag Jonathan 22.12.: „die Musik sowie Erzähler sollen jedes Mal zur Art des Videos anders gewählt werden“):** In `zeilen.py` immer `ART` setzen, den Rest machen `block/stimme.py` (`PROFILE`) und `block/tonbib.py` (`BETTEN`) automatisch: `"lustig"` = Zubenelgenubi + `hintergrund.wav` · `"geschichte"` = Orus + `geschichte.wav` · `"ernst"` = Charon + `ernst.wav` · `"herz"` = Achird · `"weltall"` = Sadaltager. Für herz und weltall fehlt noch ein eigenes Musikstück (25 vidIQ-Credits je Stück, **vorher Jonathan fragen**, neue Credits ab 1.1.). Ersetzt „immer Zubenelgenubi“ (#60) und „ein Hintergrundsound für alles“ (15.12.). Stimme weiter nie bearbeiten (#41).

> **VORPRODUKTION (Auftrag Jonathan 22.12. abends: „weitere Folgen vorproduzieren“) – ZUERST LESEN:** Diese Folgen sind reserviert und werden in einem eigenen Chat gebaut: **b22 = 23.12. `block/folge-22` (Briefkasten MORGEN), b23 = 24.12. `block/folge-23` (Zehn Kilo), b24 = 25.12. `block/folge-24` (Der kommt nie wieder).**
> - Tageslauf an einem dieser Tage: `git fetch`, dann `posten/plan.json` auf `main` prüfen. Ist `taeglich-insta-bNN` für heute eingeplant → **sofort aufhören, nichts bauen**.
> - Noch nicht eingeplant, aber der letzte Commit mit „Vorproduktion“ auf `taeglich` ist jünger als 3 Stunden → ebenfalls aufhören, die Folge ist in Arbeit.
> - Nur wenn beides nicht zutrifft: die Folge aus dem reservierten Ordner fertig machen (Stimme und Szene nicht neu erfinden) und einplanen.
> - Stand 23.12. 04:40: b22 bis b25 (DE + EN) sind alle mit dem neuen Flacker-Filter gerendert, geprüft und bis 26.12. im Plan (`posten/plan.json`). **Nicht noch einmal bauen.**
> - **Flacker-Filter (23.12.):** `tmedian` allein zerriss Gesichter und Hände schneller Figuren. Jetzt `block/filter.sh` (in `kodieren.sh`, `flicken.sh` und im Render-Workflow). Bei der Endkontrolle schnelle Stellen (Winken, Kameraflug, Zähler) mit 10 Bildern pro Sekunde ansehen, 1 Bild pro Sekunde reicht nicht.
> - **Eingeplantes Video austauschen:** neues MP4 nach `ausgabe/taeglich-<id>[-en].mp4`, dann `python taeglich/veroeffentlichen.py <id> [--englisch] --austauschen` (Zeiten bleiben).
> - **Neu reserviert (Auftrag Jonathan 23.12. „jetzt noch weiter vorproduzieren“), gleiche Regeln wie oben:** b26 = 27.12. In meiner Stadt kannst du alles umtauschen, sogar Menschen (`block/folge-26`) · b27 = 28.12. Geschichte: Victor Lustig verkauft 1925 den Eiffelturm · b28 = 29.12. Was wäre, wenn jede Tür in ein anderes Land führt · b29 = 30.12. In meiner Stadt regnet es einmal im Jahr Geld, um Mitternacht muss alles weg sein · b30 = 31.12. Geschichte: 1582 fehlen zehn Tage im Kalender · b31 = 01.01. Was wäre, wenn du zehn Sekunden zurückspulen könntest. Titelbilder kommen von Jonathan (`quer/thumbnails/PROMPT-chatgpt.md` Teil B); das Motiv muss im Video vorkommen.
> - Stand 23.12. 11:30: b26, b27, b28 (DE + EN) sind geprüft und eingeplant (27.–29.12.). b29: Drehbuch, Szene und Tonspur fertig (`plan_final.json` ist nur geschätzt), Stimme fehlt noch. b30: Drehbuch, Kulissen `block/rom.js`, Szene und Tonspur fertig (Zeitplan geschätzt), Stimme fehlt. b31: Drehbuch, `zurueck.js`, Szene und Tonspur fertig (Zeitplan nur geschätzt, neue Stimmen `blitz` = Sulafat und `toni` = Leda noch NICHT gehört, vor dem Rendern anhören). **Stimmen: Tageskontingent reicht für etwa 3 Folgen DE + EN; am 24.12. nur b29 sprechen, damit am Abend genug für das lange Video w01 bleibt.**
> - Stand 27.12.: b29 (30.12.) bis b32 (2.1., Meme-Folge) sind DE + EN geprüft und eingeplant, nicht noch einmal bauen. **Ab 03.01. (b33 „Nur der Griff“) baut wieder der normale Tageslauf; ab 04.01. ohne Geschichte (#72).** Einzelne Zeilen neben der Tonlage neu sprechen: `block/abschnitt_neu.py`.
> - **b32 = 02.01. Meme-Folge „Das Meme-Gesetz“ (`block/folge-32`):** fertig und eingeplant.
> - **b25 = 26.12. `block/folge-25` (Atomkrieg, ART ernst) ist ebenfalls reserviert.** Ab dem 02.01. wieder normal, nächste freie Nummer b33.
> - **b33 = 03.01. „Nur der Griff“ (`block/folge-33`, Idee Jonathan 26.12.: am Anfang der Schwächste, am Ende der Stärkste – alle ziehen ein Schwert, ich nur den Griff).** Drehbuch fertig und geprüft (`drehbuch_pruefen.py` ohne FEHLT, 190 Wörter), Art „In meiner Stadt …“ auf Jonathans Wunsch statt Geschichte. **Erste Folge wieder mit 3D-Blockfiguren** (`B.neuerLook({ figuren: "3d" })`). Nächster Schritt (Vorproduktions-Chat 27.12.): Stimme DE + EN, Szene (Marktplatz mit Schwertstein, Steinriese, Turnierplatz), Tonspur, einplanen 03.01. Finster als 3D-Blockfigur nachbauen (dunkel, gleiche Farbe wie STARS.finster). Kein Horror: der Riese ist ein Wächter, niemand wird verletzt.

> **NEUER LOOK + HANDLUNGSREGELN AB 23.12. (Auftrag Jonathan 22.12.: recherchieren und umsetzen, besonders Kulisse, Personen, Handlung):** Bericht `reports/Blockstadt Videos sichtbar verbessern.md`, Musterszene `block/look-demo/szene.js`, Bausteine `block/KATALOG.md` → „Neuer Look“.
> - **Einschalten:** ganz oben in `szene.js` `B.neuerLook();` statt `B.Fg.zweiD();`. Automatisch dabei: Dunst und Tiefe, feste Sonne mit echten Schatten, Laub an Bäumen/Hecken, Figuren atmen, blinzeln, holen aus und federn nach, Lichtkante, Text im sicheren Feld. `B.sonne(azimut, hoehe)` pro Ort setzen (Licht 45–60° seitlich zur Kamera), auf Wiesen `B.gras(...)`.
> - **Hände müssen berühren, was der Text sagt:** `zielR`/`zielL` = `"mund"`, `"kinn"`, `"stirn"`, `"wange"`, `"huefte"`, `"brust"` oder ein Weltpunkt (Vector3). Wer spricht, bekommt `spricht: true` (Mund folgt der Stimme) und behält seinen Ausdruck `ges`; nicht mehr `redet(t, …)`.
> - **Bild:** Gesicht der Hauptfigur in den ersten 2 s groß zeigen, Rücken nur kurz. 4–6 verschiedene Orte, jeder mit Vordergrund. Untertitel nie über Mund oder Händen. Nacht ist blau, nicht schwarz.
> - **Handlung:** Du löst mindestens 3 Szenen selbst aus (nicht nur sehen/hören). Zeilen hängen mit „also/deshalb“ oder „aber/doch“ zusammen, nicht mit „und dann“. Eine Gefahr mit Zeitdruck läuft von etwa Sekunde 25 bis 60. Eine Person pro Folge lacht dich aus, verbietet es oder wettet dagegen und bekommt am Ende die Quittung. Erklärung nie länger als 5 s am Stück. Höchstens 8 Texttafeln. Eine Pause von 0,6–1 s ohne Musik vor der größten Enthüllung. 70–80 s, 160–180 Wörter.
> - **Pflicht vor der Stimme und noch einmal nach der Szene:** `python3 block/drehbuch_pruefen.py block/folge-NN` – jedes FEHLT beheben, die Fragen am Ende beantworten.
> - **Geschichte:** vorher auf YouTube suchen, ob das Thema schon überlaufen ist (Geisterarmee: 18 fast gleiche Shorts). Mit einem seltsamen Gegenstand und einem Einsatz für dich anfangen, nicht mit Datum + Fakten.
> - **Hautfarbe:** natürliche Hauttöne, automatisch mit `B.neuerLook()` (Jonathan 22.12.: „entscheid du“). Nichts extra angeben. Thumbnails genauso.
> - **Licht (Jonathan 22.12.: „nicht so grell, nicht so verschwimmt, ein bisschen dunkler“):** ist in `look.js` eingestellt (kaum Leuchten, Lichter weich begrenzt, Nacht dunkler). In Folgen `Wt.bloom` nicht hochdrehen, keine Lampe direkt neben weißen Flächen; auf Standbildern darf nichts ausgefressen weiß sein.
> - **Größenverhältnis (Jonathan 22.12.):** Figuren passen zu Häusern und Möbeln: Haustür und Zimmertüren höher als der größte Erwachsene (Papa ≈ 5 Einheiten). In der VORSTADT ganz oben `Al.VORSTADT.gross(1.55);` aufrufen, Hausmaße danach nur messen. Erwachsene Skala 0,95–1,0, Kinder 0,74. In anderen Welten Tür gegen Papa auf einem Standbild prüfen.
> - **Endkontrolle:** `python3 block/blitzer.py <fertiges Video>` (10 s) findet einzelne Bilder, die aufblitzen. Jeden Fund ansehen, harte Schnitte und gewollte Blitze sind in Ordnung.
> - **Neu für alle Figuren (22.12.):** `pudel` (Wintermütze), `ohrenschuetzer`, `wickler`, `schlafmaske`, Zipfelmütze/Bettdecke über `f.userData.s.an`, `liegen: 1` liegt richtig im Bett, `sitz: 2` sitzt auf dem Boden, `Fg.F2.mengeEigen` (eigene Menge). Vorlage: `block/quer-q06n/szene.js`.
> - **Ehrlich bleiben:** Kein Bildschritt erhöht nachweislich die Aufrufe. In `verlauf.json` → `elemente` „neuer Look“ eintragen, damit die Wochenanalyse 3/6/10-s-Werte vergleichen kann.

> **HANDLUNG NACH BAUPLAN AB 23.12. (Auftrag Jonathan 22.12.: „wie die Handlung aufgebaut sein soll, was da fehlt“):** Vor jedem Drehbuch `block/bauplan.md` lesen (Bericht dazu: `reports/Blockstadt Handlung richtig aufbauen.md`).
> - **Pflicht:** 3 Ideen, die beste nach dem Ideentest nehmen; `HANDLUNG = {…}` in `zeilen.py` ausfüllen; `python3 block/drehbuch_pruefen.py block/folge-NN` ohne FEHLT, erst danach die Stimme. 160–180 Wörter.
> - **Was bisher am häufigsten fehlte:** Es kippt durch deine eigene Tat (Sek. 32–40), du entscheidest zwischen zwei Auswegen, die beide etwas kosten (Sek. 54–58), danach ein Preis und eine Pointe, die vorher schon zu sehen war.
> - **„Ich → Familie → Stadt → Welt“ (#48)** gilt weiter, aber nur, wenn der Schritt danach etwas für dich ändert.
> - **Nicht wiederholen:** „Opa wird blass / vor 50 Jahren“ (b14, b15, b16, b18). Opa kennt das Geheimnis höchstens in jeder fünften Folge.
> - **Entwürfe, noch ohne Stimme und ohne Szene** (dürfen verbessert oder durch eine bessere Idee ersetzt werden): 23.12. `block/entwurf/briefkasten-morgen`, 24.12. `block/entwurf/zehn-kilo`, 25.12. `block/entwurf/kommt-nie-wieder` (Berlin 1948: vorher Fakten prüfen, auf YouTube nach ähnlichen Videos suchen, Erfundenes in der Beschreibung nennen).
> - **Beschreibung (Jonathan 1.1.2027, ersetzt Like/Abo-Satz vom 22.12.):** höchstens 2 kurze Sätze plus Hashtags, nie die Musik nennen, kein Like-/Abo-Satz.
> - **Kommentar-Anlass + Kanalbesuch (Jonathan 27.12., nach dem „Trust Score“-Video):** In jede Beschreibung (DE + EN) eine kurze offene Frage zur Folge, auf die man eine eigene Antwort hat (z. B. „Hättest du Finster gerettet?“ / „Would you have saved Finster?“), keine A/B/C-Wahl, nicht im Video sprechen. Dazu ein Satz, der auf den Kanal lenkt: „Jeden Tag eine neue Folge – schau auf meinem Kanal vorbei.“ / „A new episode every day – check out my channel.“ Test ab b33: in `verlauf.json` → `elemente` „Kommentar-Frage“ eintragen; die Wochenanalyse vergleicht Kommentare je 1.000 Aufrufe vorher/nachher.
> - In `verlauf.json` → `elemente` „Bauplan“ eintragen, damit die Wochenanalyse vorher/nachher vergleichen kann.

> **NEUE ERZÄHLERSTIMME ZUBENELGENUBI (Jonathan 20.12., Issue #60):** In allen neuen Folgen (Blockstadt DE + EN, Querformat) spricht der Erzähler („ich“, cooler Junge) Gemini „Zubenelgenubi“ (lässig, verschmitzt, schnell, Ziel 130 Hz ± 1,5 HT, nur Auswahl, nie bearbeiten #41) statt Puck – automatisch in `block/stimme.py`. Ersetzt #47 für neue Folgen; alte Blockfiguren-Folgen behalten Puck (`ERZAEHLER=puck`). Geschichts-Folgen weiter Orus, Figurenstimmen unverändert.

> **2D-FIGUREN IN DER 3D-WELT FÜR ALLE NEUEN FOLGEN (Jonathan 20.12., Issue #59):** Ab jetzt keine Blockfiguren mehr in neuen Folgen (Blockstadt DE + EN und Querformat 3D), sondern die gezeichneten Rundkopf-Figuren aus `block/figuren2d.js` in der gewohnten 3D-Welt: ganz oben in `szene.js` `B.Fg.zweiD();`, Familie aus `block/bibliothek-2d/figuren.js` (ich, Opa, Mama, Papa, Bruder, Oma), Stadtrollen aus `block/bibliothek-2d/rollen.js`, ~33 Gesichtsausdrücke (`ges`), Handgesten, Comic-Symbole, 2D-Menge automatisch. Übersicht/Prüfung: `node block/bibliothek-2d/blatt.cjs gesichter|figuren|rollen`. Thumbnails müssen dieselben 2D-Figuren zeigen. Fertige/eingeplante Videos (bis q06) bleiben, wie sie sind.

> **KEINE GESCHICHTS-SHORTS MEHR (Jonathan 31.12., Issue #72):** Keine neuen Folgen mit Geschichts-Thema (DE + EN). Neuer fester Wechsel ab 04.01.2027, immer weiter so:
> **Was wäre, wenn du … → In meiner Stadt … → Was wäre, wenn du … → …** Welche Art heute dran ist: `python3 -c "import datetime as d;print(['Was wäre wenn','In meiner Stadt'][(d.date.today()-d.date(2027,1,4)).days%2])"`. 03.01. ist b33 „Nur der Griff“ (fertig geplant). Alle Hinweise unten zu Geschichts-Folgen (Orus als Erzähler, Quellen, Jahreszahl-Karten, Kriegsgeschichte) gelten nicht mehr für neue Folgen. Musik: unter jeder Folge und jedem Short der Song (#70, Jonathan 31.12. noch einmal bekräftigt).
>
> *(Alt, ersetzt am 31.12.:)* > **FESTER 3-TAGE-WECHSEL (Jonathan 15.12.): jeden Tag eine andere Art, jede Art alle drei Tage.** Reihenfolge ab 16.12., immer weiter so:
> **Geschichte → Was wäre, wenn du … → In meiner Stadt … → Geschichte → …** Welche Art heute dran ist: Tage seit dem 16.12.2026 durch 3 teilen,
> Rest 0 = Geschichte, 1 = Was wäre, wenn du …, 2 = In meiner Stadt … (z. B. `python3 -c "import datetime as d;print(['Geschichte','Was wäre wenn','In meiner Stadt'][(d.date.today()-d.date(2026,12,16)).days%3])"`).
> Gilt vor allen älteren Abwechslungs-Hinweisen (#52 „freie Story“ geht in diesen drei Arten auf: random/spannend darf jede sein). In `verlauf.json` → `thema` die Art eintragen.
>
> | Datum | Art |
> |---|---|
> | 16.12. | Geschichte |
> | 17.12. | Was wäre, wenn du … |
> | 18.12. | In meiner Stadt … |
> | 19.12. | Geschichte |
> | 20.12. | Was wäre, wenn du … |
> | 21.12. | In meiner Stadt … |
> | 22.12. | Geschichte |
> | 23.12. | Was wäre, wenn du … |
> | 24.12. | In meiner Stadt … |
> | … | weiter im selben Takt |
>
> - **Geschichte:** in `zeilen.py` `THEMA = "geschichte"` setzen → automatisch ein **neutraler Erzähler** (Musik seit 30.12. überall derselbe Song, #70) statt der Kinderstimme Puck: Gemini „Orus“ als ruhiger Doku-Sprecher (Jonathan 16.12., `block/stimme.py` → `geschichte()`; keine Akku-Tonlage-Auswahl, Papa spricht dann Charon). Dazu passend erzählt der Erzähler in der **Du-Form** (#31: „Du bist acht, als dich Soldaten …“), Familie (Opa/Mama) weiter mit eigener Stimme. Echte Ereignisse, geprüfte Fakten, keine Gewalt im Bild (#51; Beispiel 16.12. „Der Tunnel“, `vorgabe-2026-12-16-tunnel.md`).
> - **Was wäre, wenn du …:** Frage an dich als Hook, dann Ich-Erzählung (Beispiel 17.12., `vorgabe-2026-12-17-was-waere-wenn.md`; weitere Ideen: Liste der 30 Shorts in `2026-11-22-abschluss.md` Abschnitt 12, ohne Grusel #54).
> - **In meiner Stadt …:** verrückte Regel + Zahl in Satz 1 (aktuell.md, Liste der nächsten Regeln).

> **17.12. – „WAS WÄRE, WENN DU …“ IN 3D (Jonathan 15.12.):** Am 17.12. eine „Was wäre, wenn du …“-Folge im Blockstadt-3D-Stil:
> „Was wäre, wenn du eine Woche lang die Zeit anhalten könntest – aber nur für alle anderen?“ Verbindlich:
> `taeglich/analyse/vorgabe-2026-12-17-was-waere-wenn.md`. Danach gehört „Was wäre, wenn du …“ fest in die Abwechslung (#52):
> Regel („In meiner Stadt …“) · Geschichte · Was wäre wenn · freie spannende Story – nie zwei Tage hintereinander derselbe Einstieg.

> **KEIN HORROR MEHR – NUR NOCH BLOCKSTADT (DE + EN) UND QUERFORMAT 3D (Jonathan 15.12., Issue #54):** Horror-Videos werden komplett eingestellt (Dorf/„Grusel“, Horrorfiguren, Jumpscares, auch als Thema einer Blockstadt- oder Querformat-Folge). Es bleiben nur: die tägliche Blockstadt-Folge auf Deutsch und Englisch im jetzigen Stil (#45–#53) und das lange Querformat 3D. Die Horror-Bibliothek (`block/horror*.js`, `jumpscare.js`) bleibt nur im Code liegen, wird aber nicht mehr benutzt.

> **NEUE HINTERGRUNDMUSIK (Jonathan 15.12.):** *(ersetzt am 30.12., #70)* `block/musik/hintergrund.wav` ist jetzt ein sauberes, lizenzfreies Stück (keine Sprecher-Reste mehr), läuft automatisch über `tonbib` – für alle Folgen, auch Horror/Grusel. Nichts von Hand ändern.

> **TEST 16.12. – REINE GESCHICHTS-FOLGE „DER TUNNEL“ (Jonathan 15.12.):** Morgen (16.12.) keine „In meiner Stadt“-Regel, sondern eine Folge, die
> nur auf Geschichte aufbaut: Du als kleines Kind im Vietnamkrieg, Soldaten verfolgen dich, du versteckst dich im Busch, findest ein getarntes Loch,
> kriechst in die Tunnel von Củ Chi, erklärst im Detail, wie sie gebaut sind, und entkommst durch einen Ausgang unter dem Fluss. **Verbindlich:
> `taeglich/analyse/vorgabe-2026-12-16-tunnel.md`** (geprüfte Fakten, Grenzen: keine Gewalt im Bild, Story-Gerüst, nötige Bibliotheks-Teile).
> DE + EN wie immer. Danach wieder normal abwechseln (#52).

> **NICHT IMMER „IN MEINER STADT“, AUCH RANDOM + SPANNEND, MUSIK FLÜSSIGER (Jonathan 14.12. abends, Issue #52) – geht allem Älteren vor:**
> - Eine Folge **muss nicht mehr mit „In meiner Stadt …“ anfangen**. Erlaubt sind wieder **spannende und random Storys** (ersetzt den Teil
>   „keine Random-Videos, nur noch ‚In meiner Stadt …‘“ aus #45/#46). Abwechseln: „In meiner Stadt …“-Regel, Geschichte (#51), freie spannende
>   oder verrückte Storys. Nie zwei Tage hintereinander derselbe Einstieg.
> - Was bleibt: Du-/Ich-Erzählung (#31), Hook in den ersten 3 s mit Zahl oder unmöglichem Bild und persönlichem Problem, alle 8–12 s eine
>   Steigerung, offene Frage, Twist, starkes letztes Bild (#47), crazy Bilder (#48), **realistische Bilder** (#46: nichts steckt ineinander),
>   Familie mit eigener Stimme, 70–80 s, keine A/B/C-Frage, keine Fortsetzung. Random heißt verrückte Idee, nicht unlogisch: die Story braucht
>   trotzdem einen roten Faden („Grill-Rakete“ v05 war zu beliebig).
> - Beispiele für freie Einstiege: „Ich habe aus Versehen 1 € im Jahr 1492 liegen lassen.“ · „Heute Nacht hat mein Hund 40.000 € überwiesen.“ ·
>   „Seit gestern bin ich der einzige Mensch, der Opas Gedanken hört.“
> - **Melodie = Hintergrundmusik flüssiger (Jonathan 14.12.):** passiert automatisch in `block/tonbib.py`: Pegelausgleich des Betts mit
>   0,5-s-Fenster (füllt die Löcher vom herausgetrennten Sprecher), beim festen Hintergrundsound nur noch −1 dB langsames Ducking (vorher −3 dB
>   je Zeile), Geräusch-Spitzen senken nur die Geräusche, nicht die Musik. Gemessen an b15: Pegelsprünge > 4 dB 28 → 8. Nichts von Hand ändern,
>   die Stimme bleibt unbearbeitet (#41), an der Stimme selbst ändert sich nichts.

> **GESCHICHTE ALS THEMA (Jonathan 14.12. abends, Issue #51): Ab der Folge am 15.12. mehr geschichtliche Themen ausprobieren.**
> Das Format kann „In meiner Stadt …“ mit einer verrückten Regel sein (muss aber nicht, #52), Satz 1 nur Regel + Zahl (≤ 12 Wörter), Satz 2 Geständnis mit Bild,
> Wunsch/Geld für dich als Kind, Eskalation ich → Familie → Stadt → Welt, Twist, 70–80 s, Familie mit eigener Stimme (#45–#48, aktuell.md).
> Neu: Die Regel oder die Handlung führt durch **echte Geschichte**. Jedes Ereignis wird sichtbar gezeigt (eigene Kulisse/Objekt, Jahreszahl als Karte).
> - **Fakten müssen stimmen** (vorher prüfen: Jahr, Ort, Person) und werden direkt erzählt, nie „Echter Fakt“ (#2). Lieber bekannte Ereignisse,
>   die jedes Kind kennt: Pyramiden (Cheops-Pyramide, vor über 4.500 Jahren), Buchdruck (Gutenberg, um 1450), Kolumbus erreicht Amerika (1492),
>   erste Mondlandung (Apollo 11, Juli 1969, Neil Armstrong), Mauerfall in Berlin (9. November 1989), Dinosaurier, Römer, Ritterburgen.
> - **Auch Kriegsgeschichte und Taktiken sind erwünscht (Jonathan 14.12.: „wie Taktiken vom Vietnamkrieg“):** die Tricks, Verstecke und
>   Erfindungen stehen im Mittelpunkt, nicht das Töten: keine Toten, kein Blut, keine Kampfszenen im Bild, niemanden verherrlichen, nüchtern
>   und korrekt bleiben. Beispiele: Tunnel von Củ Chi (Vietnamkrieg, über 200 km Gänge auf mehreren Ebenen, Küchen mit Öfen, die den Rauch weit
>   weg leiteten, winzige getarnte Eingänge), Ho-Chi-Minh-Pfad (Versorgungswege durch den Dschungel von Laos und Kambodscha), die „Geisterarmee“
>   im Zweiten Weltkrieg (aufblasbare Gummi-Panzer und Lautsprecher-Lärm als Täuschung), die Enigma und Alan Turing, die römische
>   „Schildkröte“, das Trojanische Pferd (Sage, als Sage erzählen). Zahlen und Namen vor dem Schreiben nachprüfen. Realismus #46 bleibt.
> - Bibliothek nutzen: `WUESTE` + `O.pyramide`, `THRONSAAL`, `O.krone`, `O.fackel`, `O.rakete` + `WELTALL` (Mond). Fehlt etwas (Segelschiff,
>   Berliner Mauer, Ritterburg, Römer-Helm, Druckerpresse), es **in der Bibliothek** bauen und in `KATALOG.md` eintragen.
> - Ideen (Empfehlung zuerst, jede nur einmal, danach unten in „Benutzte Regeln“ eintragen):
>   0. Frei, ohne „In meiner Stadt“ (#52): „Unter meinem Kinderzimmer habe ich einen Tunnel gefunden. Er ist 200 Kilometer lang.“ – Opa
>      erkennt ihn: So haben sie im Vietnamkrieg gebaut (Củ Chi): getarnte Eingänge, Küche ohne Rauch, Schlafräume unter der Erde.
>   1. „In meiner Stadt bekommst du für jede Jahreszahl, die du weißt, tausend Euro.“ – „Und ich habe heute Nacht das ganze Geschichtsbuch
>      auswendig gelernt.“ Beweis-Montage durch 1492, 1969, 1989 … mit Zähler; Opa: „Ich war 1989 an der Mauer.“
>   2. „In meiner Stadt kannst du für einen Euro einen Tag in jedes Jahr der Geschichte reisen.“ – „Und ich habe gestern mein Handy im Jahr 1492 vergessen.“
>   3. „In meiner Stadt lebt jede Straße in einem anderen Jahrhundert.“ – „Und mein Schulweg führt durch drei davon.“
> - In `verlauf.json` → `thema` „Geschichte“ vermerken, damit die Wochenanalyse (19.12.) Geschichte gegen die bisherigen Regeln vergleichen kann.

> **PERFEKTE STIMME = AKKU-FOLGE (Jonathan 29.11. abends):** Die Stimme aus „In meiner Stadt hat jeder einen Akku über dem Kopf“
> (`block/folge-05`) ist die perfekte Stimme, genau diese Tonlage überall (DE + EN, Blockstadt und Querformat 3D): Puck,
> **Median 206 Hz, jeder Abschnitt 197–215 Hz** (±0,75 Halbtöne). `block/stimme.py` fragt jeden Abschnitt so lange neu an, bis er
> im Fenster liegt (`VERSUCHE`, Standard 3 – Jonathan 01.12.: weniger Anfragen, lieber knapp außerhalb als Kontingent leer; ACHTUNG-Abschnitte nur neu, wenn deutlich daneben), und meldet „ACHTUNG …“, wenn nicht – dann den Abschnitt mit kleineren Stücken neu
> erzeugen (`neu_en_abschnitt.py <A> <B>` mit `GRUPPE=2`, Beispiel `block/vorrat-02`). Nie pitchen (Issue #41), nur auswählen.
> Englisch liegt Puck von selbst tiefer (140–180 Hz): `GRUPPE=2`–`3` nehmen, das trifft deutlich öfter. Beim Prüfen die
> Abschnitts-Tonhöhen in `plan.json` → `abschnitte` ansehen.
>
> **NEU (Jonathan 29.11., Issue #48) – Musik, Flackern, crazier Storys (DE + EN, auch Querformat 3D):**
> - **Musik näher am Original:** passiert automatisch in `block/tonbib.py` (`bett_vorbereiten`): Bett in Stereo, Pegel geglättet,
>   Schleife am passenden Punkt, Ducking nur −3 dB. Nichts von Hand ändern, die Stimme bleibt unbearbeitet (#41).
> - **Flackern reduzieren:** Kodieren **nur noch** mit `block/kodieren.sh <frames> <mix_fertig.wav> ausgabe/taeglich-<id>.mp4`
>   (Filter `tmedian` gegen dünne flackernde Kanten, b05: 25 → 3 Stellen). Vorher wie immer `entflackern.py`.
> - **Crazier Storys:** Die Regel muss absurd und übertrieben sein („wer lügt, schrumpft 1 cm“, „alles, was du 10 s festhältst,
>   gehört dir“), nicht brav. Eskalationsleiter ich → Familie → ganze Stadt → Land/Welt, mindestens 3 Crazy-Bilder, die man
>   sieht, große konkrete Zahlen, Twist, der die Regel umdreht oder ausnutzt. Check: Würde ein 12-Jähriger das weitererzählen?
>   Sonst verrückter machen. Realismus (#46) gilt weiter: Die Idee ist verrückt, die Bilder sehen echt aus.
>
> **NEU (Jonathan 29.11., Issue #47) – gilt für jede künftige Folge (DE + EN):**
> - **SPANNENDER, FESSELND:** Die Geschichte muss einen packen und bis zum Ende festhalten. Pflicht in jeder Folge:
>   (1) Hook mit Regel + persönlichem Problem in den ersten 3 s („… und ich bin der Einzige, der …“), (2) etwas steht auf dem
>   Spiel (Geld, Familie, Zuhause, Freund, die ganze Stadt), (3) alle 8–12 s eine Steigerung oder kleine Wendung, nie zwei
>   ruhige Zeilen hintereinander, (4) offene Frage im Kopf des Zuschauers („Was ist in der Kiste?“), die erst am Ende aufgelöst
>   wird, (5) Wendung, die keiner kommen sieht, und ein starkes letztes Bild/letzter Satz. Vor dem Sprechen jede Zeile fragen:
>   „Würde ich hier weiterschauen?“ – wenn nicht, streichen oder schärfer machen.
> - **NACH DEM FERTIGSTELLEN ALLES ÜBERPRÜFEN (Endkontrolle, vor dem Veröffentlichen):** das fertige MP4 (nicht nur Standbilder)
>   prüfen: Kontaktbogen im 0,5-s-Abstand über die ganze Länge (Realismus #46: nichts steckt ineinander/ragt durch, Figuren stehen
>   auf dem Boden, Kamera nicht in Objekten, Gesichter frei, Text im Bild richtig und in der richtigen Sprache), erstes Bild
>   nicht schwarz, Spracherkennung über die Mischung gegen den Text (jede Zeile, richtige Sprecherstimme), Länge/Bild/Ton synchron,
>   Untertitel passend zum gesprochenen Wort, Hintergrundsound da, keine Lücke/kein Knacken. Erst wenn alles passt, veröffentlichen;
>   sonst korrigieren und neu rendern. Ergebnis kurz in `verlauf.json` → `endkontrolle` notieren.
> - **VERSCHIEDENE STIMMEN:** Du selbst (Erzähler) = Puck, **Opa = Gacrux, Mama = Kore**, Papa = Orus. Jede Folge hat
>   möglichst 1–3 Zeilen wörtliche Rede von Opa/Mama/Papa. In `zeilen.py` einfach `"opa: Ich habe den ganzen Winter verschlafen!"`
>   (nur die wörtliche Rede, ohne „sagt Opa“); `block/stimme.py` spricht die Zeile dann mit der Figurenstimme (unbearbeitet,
>   Issue #41). Englisch genauso (`"mama: …"`). Im Bild sieht man dabei die sprechende Figur.
>
> **NEU (Jonathan 26.11., Issue #45) – gilt vor allem, was weiter unten steht:**
> - **Keine fortlaufende Serie mehr** („keine Folge 4“). Jede Folge ist **eigenständig** und hat eine **neue verrückte Regel der Stadt**,
>   z. B. „In meiner Stadt bekommst du Geld fürs Schlafen“, „… Geld, wenn dich jemand anlügt“, „… kein Geld fürs Arbeiten“.
>   Erster Satz = die Regel (Hook), danach Folgen der Regel, Eskalation, Wendung/Pointe am Ende (wie Vorrat 04/05).
> - **Keine Mitmach-Frage A/B/C mehr, kein Top-Kommentar, keine Abstimmung** (Schritt 4 entfällt). Eine einfache Kommentar-Frage
>   im Beschreibungstext ist erlaubt („Welche Regel soll meine Stadt als Nächstes haben?“).
> - Jeden Tag eine **andere Regel und eine andere Welt/Kulisse**, nie eine Regel wiederholen: vorher `taeglich/verlauf.json`
>   (art „blockstadt“) und `block/vorrat-*/zeilen.py` durchsehen und die neue Regel unten in „Benutzte Regeln“ eintragen.
> - **REALISTISCH, KEINE RANDOM-VIDEOS (Jonathan 26.11., Issue #46):** Alles muss sozusagen realistisch aussehen – nichts steckt
>   ineinander (z. B. Rakete nicht in etwas drin), nichts ragt durch Wände/Möbel/Fahrzeuge, alles steht auf dem Boden. Standbilder
>   genau darauf prüfen. Keine Random-Folgen wie „Grill-Rakete“ (v05) mehr, nur noch „In meiner Stadt …“ mit einer Regel.
> - **Datenvorgaben:** vor dem Schreiben `taeglich/analyse/aktuell.md` lesen (Wochenanalyse, samstags), u. a. Regel + Zahl im ersten Satz, Reihenfolge der nächsten Regeln.
> - **Nur noch 3D-Videos.** Die Nischen-Videos „Was wäre, wenn du …“ / „So baust du …“ (alter 2D-Stil) sind eingestellt.
>   Die englischen Konten bekommen deshalb täglich die englische Blockstadt-Folge (Abschnitt „Englische Blockstadt“ unten).
> - Fester Hintergrundsound (Issue #44), Stimme Puck unbearbeitet (Issue #41), 1440p rendern, kein Wackeln, kein Flackern.
> - Ist eine fertige eigenständige Folge im Vorrat (`block/vorrat-*`, status „vorrat“ in `verlauf.json`), darf sie bei Zeitnot
>   eingeplant werden; Vorrat-Folgen mit A/B/C-Frage am Ende nur nach Kürzen der Frage (YouTube-/plan-Schnitt über `zusammen(..., ohne=…)`).
>
> **Benutzte Regeln:** Lügen-Zahl über dem Kopf (v01), Geld fürs Schlafen (v02), gute Tat = Stern (v03), angelogen werden = +100 $ (v04), Grill-Rakete (v05, Random – so nicht mehr, #46), 100 Wörter am Tag (Querformat q03, 28.11.), Akku über dem Kopf (b05, 28.11.); gesendet: v05 (26.11.), v04 (27.11., gekürzt ohne Frage), b05 (28.11.), v02 (29.11., gekürzt ohne Frage, neu in 1440p, #46-Korrektur), Nein = +10 €, Ja = −50 € (b06, 30.11.), jede Stunde Handy = −10 cm Größe (b07, 01.12.), alles, was du um Mitternacht sagst, wird eine Stunde lang wahr (b08, 02.12.), Kinder bekommen das Gehalt, Eltern nur 5 € Taschengeld (b09, 03.12., gesendet 04.12.), alles gratis, aber nur rückwärts laufend – Schritt vorwärts = 1.000 € (b10 „Rückwärts“, gesendet 05.12., DE + EN), 100 € pro Stunde Zocken, jede verlorene Runde −1.000 € (b11 „Zocken“, 06.12., DE + EN), 50 € für jedes Gemüse, jede Süßigkeit macht dich ein Jahr älter (b12 „Gemüse“, 07.12., DE + EN), um 22 Uhr geht überall der Strom aus, nur unser Haus leuchtet – Opa tritt im Keller (Querformat q04, 11.12.), alles, was du zehn Sekunden festhältst, gehört dir (b13 „Festhalten“, 12.12., DE + EN), jeden Montag ist das jüngste Kind 24 Stunden Bürgermeister (b14 „Kinder-Bürgermeister“, 13.12.), für jede Eins tausend Euro – goldener Stift, der nur Einsen schreibt (b15 „Goldener Stift“, 14.12.), frei + Geschichte: Unter meinem Bett beginnt ein 200-km-Tunnel – Cu Chi im Vietnamkrieg, Mama kocht unten (b16 „Tunnel“, 15.12., Idee 0 benutzt), reine Geschichte: Ich (8) 1966 auf der Flucht durch den Dschungel, Holzklappe → Củ Chi, Ausgang unter dem Saigon-Fluss, heute Opa im Museum (b17 „Der Tunnel“, 16.12., Art Geschichte, DE + EN), Was wäre wenn: Zeit eine Woche anhalten – Opa hält sie seit 50 Jahren an und ist erst 60, Papa hat graue Haare (b18 „Zeit anhalten“, 17.12., DE + EN), wer jemanden zum Lachen bringt, bekommt 1 €, wer jemanden zum Weinen bringt, zahlt 100 € – Opa und Herr Grau, Riesenfurzkissen (Querformat q05, Text 18.12., erscheint 23.12.), reine Geschichte: Mauerfall 9.11.1989 – du (10) im Osten, Opa blinkt gegenüber, Pressekonferenz „sofort, unverzüglich“, Bornholmer Straße, Begrüßungsgeld, Twist: Regel sollte erst am nächsten Morgen gelten (b19 „Mauerfall“, 19.12., Art Geschichte, Erzähler Orus, DE + EN), Was wäre wenn: deine Eltern einen Tag lang deine Kinder – Vertrag, Papa mit Ranzen an der Tafel (Note 6), Mama vor Brokkoli, 50 Pizzen mit Papas Karte, ganze Stadt/Welt tauscht, Rechnungen + Chef, Eltern zocken, Kleingedrucktes: verlängert sich automatisch um 1 Jahr (b20 „Eltern-Tausch“, 20.12., DE + EN), ein Haus gehört dem, der zuletzt darin geschlafen hat – Frau Krall (Schlafkönigin, Schlafkolonne) an Heiligabend in Mamas Bett, 400 Wecker auf den Dächern, Opa schläft als Weihnachtsmann auf dem Dachboden (Querformat q06, 20.12., erscheint 23.12.), reine Geschichte: Geisterarmee 1944/45 – du (10) siehst vier Soldaten einen Panzer über den Köpfen tragen („Wir Amerikaner sind eben sehr stark“), nachts 50 Gummipanzer, Lautsprecher, 42 kg, Wachposten „kein Wort“, Rhein März 1945 (600 Attrappen), 40 Jahre geheim, Opa erzählt seitdem, er habe allein einen Panzer gehoben (b21 „Geisterarmee“, 22.12., Art Geschichte, Erzähler Orus, 2D-Figuren, DE + EN) – hier ergänzen

## Alte Fassung (bis 25.11., nur noch als Werkzeug-Referenz)

Jonathans Auftrag vom 22./23.11.: Auf den deutschen Kanälen erscheint jeden Tag 1 Folge der Blockstadt-Serie, auf TikTok, Instagram und YouTube.
- **Ende jeder Folge:** eine offene Frage mit 3 Antworten (A/B/C). Die Zuschauer schreiben ihre Wahl in die Kommentare.
- **Nächste Folge:** setzt das um, was die meisten gewählt haben.
- **Verbindlich:** `block/README.md` und `block/KATALOG.md`, also Bibliothek und Regeln.

Arbeite selbstständig, ohne Rückfragen, auf Deutsch. Qualität vor Quantität (#30).

## Feste Regeln (Jonathan)

- **MARKEN ERLAUBT (24.11., Issue #42):** Marken und Spiele dürfen genannt und gezeigt werden, Logos möglichst detailgetreu.

- **STIMME UNVERÄNDERT (24.11. abends):** Die Stimme wird nicht bearbeitet – keine Tonhöhe, kein Kompressor/EQ, kein Tempo, kein Begrenzer, kein `loudnorm`. Nur Musik und Geräusche anpassen. Zum Kodieren `block/lautheit.py` (fester Faktor). Details: `block/README.md` → „Stimme unverändert“.

- **Stil:** wie Folge 1. Nachtstadt, Blockfiguren, Ich-Erzählung („In meiner Stadt …“ in Folge 1; ab Folge 2 geht es direkt weiter). Papa, Oma und die Schatten-Wesen bleiben.
- **Stimme:** Gemini „Puck“ als Kinderstimme, **fröhlich und mitreißend wie ein Storytime-Kind** (Jonathan 23.11. abends: „noch nicht dieses Etwas, mehr freudige Stimme wie im Vorbild“). Immer über `block/stimme.py` (`erzeugen` + `zusammen`): kurze Abschnitte (3 Zeilen), Auswahl nach Sprachmelodie, kurze Pausen (0,12 s, Spannungspausen höchstens +0,45 s), keine Radio-Kette, **keine** Tonhöhen-Angleichung (Issue #41, die Stimme bleibt unbearbeitet).
- **Lautstärke:** Die Stimme liegt seit 30.12. **rund 18 LU über der Musik** (Jonathan: „aber leise“, #70; vorher 12), Geräusche bleiben wie bisher. `Ton.mischen()` in `block/tonbib.py` pegelt das automatisch und gibt den Abstand aus; nie `musik_laut=` setzen (das ist der alte, zu laute Hintergrund von Folge 1).
- **Musik:** überall derselbe Song (#70), automatisch über `block/tonbib.py` mit `Ton.musik([...])`.
- **Bild:**
  - Kein Kamera-Wackeln, nichts darf flackern. Das Gerüst `block/folge.js` sorgt dafür.
  - Ein-Wort-Untertitel in Gelb.
  - Große Autos.
  - Figuren immer mit `struktur: true` (Stoff und Haare wie im Vorbild, seit 23.11.). Objekte und Straßenzüge aus `block/objekte.js` und `einkaufsstrasse()` nutzen, damit die Kulissen voll und lebendig wirken.
  - Erstes Bild nie schwarz.
- **Ende:** „Was soll ich jetzt tun?“, dann 3 kurze Antworten in einem Satz, dann „Schreibt es in die Kommentare. Was die meisten sagen, mache ich.“ Dazu die Karten A/B/C im Bild.
- **Längen:**
  - TikTok und Instagram: volle Länge, ideal 75–110 s.
  - YouTube: höchstens 89 s. `zusammen_yt.py` lässt Nebensätze weg und läuft höchstens 6 % schneller.
- **Uhrzeiten (Berlin, das Skript streut ±30 min):**
  - Instagram **Test (Issue #68):** 28.12.–03.01. 17:00 · 04.–10.01. 12:00 · 11.–17.01. 17:00, danach der Sieger (Follows pro 1.000 erreichte Konten); vorher 12:00
  - YouTube **Mo–Fr 13:30, Sa/So 11:00** (Jonathan 21.12., YT-Studio-Echtzeit: Zuschauer aktiv ca. 7–20 Uhr, werktags vormittags schwach wegen Schule, Wochenende ganztags stark, nach 21 Uhr fast nichts → früh am Tag posten, damit der Short viele aktive Stunden bekommt; ist die Folge später fertig: sofort, nie nach 19:00)
  - TikTok 19:00

## Erzählmittel aus dem Vorbild-Video (Jonathan 23.11.: „die Elemente auch bei uns verwenden“)

Nur die Mittel übernehmen, nie Inhalte (keine Lava-Stunde, keine Mammuts, keine Werbung). Bausteine dafür in `block/alltag.js` (siehe `KATALOG.md`).
- **Beweis-Montage nach dem Hook:** Auf die Behauptung folgen 2–3 schnelle Alltagsbeweise, jeder an einem neuen Ort (Küche, Schule, Omas Stube, Straße) und jeder mit einem kleinen Witz.
- **Bekannte Personen mit Gag:** Lehrer, Oma, bester Freund und Papa tun etwas Lustiges, das zur Regel der Stadt passt. Zum Beispiel schreibt der Lehrer das falsche Wort an die Tafel, oder Oma bestellt im Internet etwas Verrücktes, mit Preisschild.
- **Bildschirm als Fenster:** Handy, Fernseher oder Großbildschirm zeigen eine zweite Szene. Wo es passt, einmal pro Folge der **Flug ins Handy** (`kamera.insHandy` → `kamera.imHandy`) als Übergang in die Handlung.
- **Text in der Welt:** Tafel, Schild, Handy-Seite, Fehlermeldung. Nur kurze Wörter, groß lesbar, nie mehr als eine Zeile gleichzeitig zum Lesen.
- **Tempo:** Etwa alle 2 s ein neues Bild, jede Zeile mindestens eine eigene Einstellung. Mischen aus Totale, Über-die-Schulter, Gesicht in Nahaufnahme (`staunen`, `angst`) und Blick aufs Handy.
- **Wendepunkt:** „Aber …“ oder „Doch dann …“ nach etwa einem Drittel, danach ein Spektakel-Höhepunkt mit eigenen großen Wesen oder Massen.
- **Zeitraffer mit Uhrzeit (24.11.):** „8 Uhr … 9 Uhr … Mittag …“, jede Uhrzeit ein eigenes kurzes Bild mit Uhr in der Welt (Wecker, Wanduhr, `leinwand`).
- **Laufender Zähler (24.11.):** Wenn es um Geld, Punkte oder Anzahl geht, zählt `Z_.zaehler` sichtbar mit (grün hoch, rot runter). Das ist ein starker Dopamin-Moment.
- **Doppelte Wendung (24.11.):** Der Plan scheint aufzugehen, dann kommt die Wendung („alle hatten denselben Plan“), und danach dreht sich alles um (der Zähler läuft rückwärts). Am Ende steht ein kurzer, witziger Satz einer bekannten Person (Opa, Oma).
- **Bunte Kleinstadt als Ort (Jonathan 23.11. abends):** Außenszenen bevorzugt im `BUNTDORF` (bunte Reihenhäuser, Läden, Dorfplatz mit Brunnen, Skyline), tagsüber oder im Abendrot, wie in den Vorbild-Videos. Die Nachtstadt bleibt für Grusel und Stromausfall.
- **Helle Szenen als Kontrast:** Tag (`U.uTag = 1`, dazu `U.uWolken = 1` für blauen Himmel mit Wolken und bunte Häuser), bunte Innenräume und Feier-Effekte (Konfetti, Ballons, Regenbogen) sind erlaubt. Die Stadt bleibt aber meist nachts, das ist unser Wiedererkennungszeichen.

## Story-Richtung „Herz“ (Jonathan 24.11.: „Story sollte auch mal in die Richtung gehen danach“)

Vorbild: `block/vergleiche/2026-11-24-erstes-wort.md`. Nach dem aktuellen Spannungsbogen (oder wenn die Abstimmung es zulässt) kommen auch **emotionale Geschichten mit Herz** dran, nicht nur Grusel und Action:
- **Aufbau:**
  1. Die Regel der Stadt.
  2. Eine Figur wird von allen missverstanden. Sie gilt als gierig, komisch oder gefährlich, und „ich“ mache mit.
  3. Kleine Hinweise, dass etwas nicht stimmt (müde, Husten, kaputte Schuhe).
  4. Eine falsche Beschuldigung, keiner entschuldigt sich.
  5. Zusammenbruch, „ich“ helfe zum ersten Mal.
  6. Eine dritte Person (Schwester, Oma) erzählt die Wahrheit: Die Figur hat heimlich ein großes Opfer gebracht.
  7. Ein letzter Satz, der alles umdreht.
- **Ich-Erzählung bleibt.** „Ich“ bin derjenige, der falsch lag und es am Ende versteht. So fühlt sich der Zuschauer mitschuldig, und das wirkt stärker.
- **Bild:** viele Nahaufnahmen von Gesichtern (`traurig`, `weinen`, `kneifen`, `muede`, `schwitzen`), ruhige Kamera, gedämpfte Musik (`traurig`, `stille`), zum Schluss Stille.
- **Ende:** Auch hier gibt es eine Mitmach-Frage, aber eine leise, zum Beispiel „Was soll ich ihm sagen?“ mit A/B/C.
- **Grenzen:** nie Blut, nie Gewalt. Krankheit nur andeuten (Husten, Krankenhausbett), kein Tod im Bild.

## Story-Richtung „Fesselnd“ (Jonathan 24.11.: „auch sowas in die Richtung, was fesselnd ist“)

Vorbild: `block/vergleiche/2026-11-24-ein-tag.md` (69 s, sehr dicht). Merkmale, die wir übernehmen:
- **Eine sichtbare Regel mit Zahl:** Jeder sieht etwas über dem Kopf, zum Beispiel eine Zahl oder einen Text (`Al.kopfzahl`, für die ganze Menge `B.mengeZahlen`). So versteht man die Regel in einer Sekunde.
- **Beispiel-Salve:** 4–5 Leute aus der Stadt mit Zahl und einem witzigen Halbsatz („Opa: nur noch 3 – deshalb fährt er heute zum ersten Mal Achterbahn“).
- **Die Hauptperson ist die Ausnahme:** „Und ich? Bei mir steht seit meiner Geburt …“
- **Montage:** Die Hauptperson lebt die Regel aus, mit 4–6 schnellen Bildern, jedes mit Pointe, alle 1–1,5 s ein Schnitt (Wisch-Übergang `B.wisch`).
- **Wendung in den letzten 10 s**, die alles umdreht: Über **allen** Köpfen steht plötzlich dieselbe Zahl, und Gewitterwolken ziehen auf (`U.uGewitter`). Danach sofort die Mitmach-Frage A/B/C.
- **Länge 65–75 s**, Sätze höchstens 8 Wörter.

## Story-Richtung „Paradox-Komödie“ (Jonathan 24.11.: „auch so Storys wie diese“)

Vorbild: `block/vergleiche/2026-11-24-pech.md`. Eine verdrehte Regel, bei der **das Gute schlecht ist** (oder umgekehrt), und „ich“ habe genau das Falsche:
- **Regel mit Preisliste:** 3 Beispiele mit steigenden Beträgen oder Punkten („Bus verpasst: 100 €, Regen: 500 €, Haus kaputt: 1 Million“), dabei läuft der Zähler (`Z_.zaehler`).
- **Nachbar und Reichster als Beweis**, jeder in einem Satz mit Bild-Gag (Blitz `Al.blitz`, Regenwolke `Al.regenwolke`).
- **„Und ich? Ich habe ein riesiges Problem.“** Ich bin die Ausnahme.
- **Drei Versuche, die jeweils ins Gegenteil kippen**, jeder endet mit „0 €“ als roter Zähler. Die Steigerung ist wichtig: Der dritte Versuch ist der verrückteste.
- **Offizielle Stelle bestätigt es** (Schalter, Scanner-Bildschirm mit `leinwand`: „0 %“).
- **Tiefpunkt** auf dem Bett, Abendrot (`U.uAbend`), leise Musik.
- **Paradox-Pointe als Nachricht aufs Handy** (`handySeite`), die die Regel auf sich selbst anwendet. Danach folgt bei uns die Mitmach-Frage statt des Happy Ends.

## Test ab 24.11. (Jonathan 23.11.: „als Test einfach morgen verwenden“)

Ab Folge 2 kommen die neuen Bibliotheks-Elemente zum Einsatz. Jede Folge nutzt mindestens:
- Figuren mit `struktur: true`. Die Gesichter liegen automatisch auf dem runden Kopf.
- Mindestens **3 neue Elemente**, sonst wiederholt jede Folge dieselben Bilder. Zur Auswahl:
  - Kulissen: `VORSTADT`, `einkaufsstrasse()`, `AULA`, `KLASSE`, `KUECHE`, `STUBE`
  - Erzähl-Werkzeuge: Flug ins Handy, Großbildschirm, Tafel/Schild (`leinwand`), Geld-Zähler (`Z_.zaehler`), Geldscheine
  - Figuren-Zubehör: Propellermütze, Sonnenbrille, Muster
  - Objekte: `riesenTier`, `objekte.js` (Haus, Schule, Sportwagen, Bus, Tiere …)
- Die Erzählmittel oben (Beweis-Montage, Zeitraffer, Zähler, doppelte Wendung), soweit sie zur gewählten Antwort passen.

Vor dem Schreiben `node block/katalog_bilder.cjs alle` laufen lassen und `block/katalog/uebersicht.jpg` ansehen, damit klar ist, was es gibt. In `verlauf.json` → `block-bNN.elemente` eintragen, welche neuen Elemente benutzt wurden. Das braucht die Wochenanalyse.

Fehlt für die Geschichte ein Element: es in der Bibliothek bauen (Regeln im Skill `bibliothek`, `.claude/skills/bibliothek/SKILL.md`), nie nur in der Folge.

## Ablauf

1. **Repo vorbereiten:**
   ```
   cd /home/user/animierte-serie && git fetch origin taeglich main && git checkout -B taeglich origin/taeglich
   pip install -q -r requirements.txt
   (cd block && npm ci --ignore-scripts)
   python3 -m http.server 8767 --directory block &
   ```
2. **Schon erledigt?** Steht in `posten/plan.json` auf `main` schon `taeglich-insta-bNN` mit heutigem Datum, hier aufhören.
3. **Lesen:**
   - `block/README.md` und `block/KATALOG.md`;
   - die letzte Folge (`block/folge-NN/zeilen.py`, `szene.js` bzw. `szene.html`);
   - `taeglich/verlauf.json` → Eintrag `block-bNN` mit `antworten`.
4. **Abstimmung auswerten:**
   - Workflow „Posts einplanen“ (`posten.yml`, `main`) mit `kommentare=true` starten, warten bis fertig, `git fetch origin main`, dann `python3 block/stimmen.py NN`.
   - Es gewinnt die Antwort mit den meisten Nennungen über alle Plattformen. Gültig sind A/B/C oder eindeutige Stichwörter aus den Antworten.
   - **Nie ein Ergebnis erfinden.** Ohne gültige Stimme entscheidet die spannendste Antwort, und die Folge sagt nicht „ihr habt gewählt“.
   - Das Ergebnis in `verlauf.json` → `block-bNN.ergebnis` eintragen.
5. **Geschichte der neuen Folge:**
   - Beginnt direkt mit der gewählten Handlung, zum Beispiel „Ich habe das Licht angemacht. …“.
   - Ein Spannungsbogen mit Spektakel-Höhepunkt, wie die Laternen in Folge 1.
   - Endet mit neuer Gefahr und neuer Frage.
   - 22–28 Zeilen, kurze Sätze, Ich-Erzählung.
   - Jede Zeile bekommt eine Stimmung (siehe `tonbib.py`).
   - Eigene Ideen, nie Inhalte fremder Videos übernehmen.
6. **Ordner `block/folge-NN/`:**
   - `zeilen.py` mit Zeilen und Stimmungen.
   - Stimme: kleines `stimme.py` in der Folge, das `from stimme import erzeugen, zusammen` (Ordner `..`) nutzt: `erzeugen(zeilen, '.')`, dann `zusammen('.', extra={…})` und `zusammen('.', extra={…}, yt=True, ohne=[{…}])`. Nicht mehr `folge-01/stimme4.py` kopieren.
   - **2D-Figuren (#59, Hochkant genauso wie Querformat):** `szene.js` beginnt nach den Imports mit `B.neuerLook();` (22.12., vorher `B.Fg.zweiD();`) und holt die Familie mit `const { ich, opa, mama, papa, bruder, oma } = await import("../bibliothek-2d/figuren.js");` (nach `await B.laden()`), Nebenfiguren mit `Fg.figur({ ...ROLLEN.xyz })` aus `../bibliothek-2d/rollen.js`. Ältere Folgen (bis folge-20) sind Blockfiguren – beim Abschauen von dort keine eigenen Familien-`Fg.figur(...)` übernehmen. Testszene hochkant: `FOLGE=bibliothek-2d node block/mitten.cjs 2,6,10,14,18`.
   - `szene.js`: nur Ereignisse und Einstellungen. Alles Wiederkehrende kommt aus `../folge.js`, Kulissen, Objekte und Figuren aus der Bibliothek (`KATALOG.md`).
   - Neue Kulissen oder Objekte kommen **in die Bibliothek** (`requisiten.js` usw.), nicht in die Folge, und werden in `KATALOG.md` eingetragen.
7. **Standbilder:**
   - `FOLGE=folge-NN node block/mitten.cjs alle`, als Kontaktbogen ansehen.
   - Prüfen: keine Kamera in Objekten, nichts verdeckt Gesichter, Karten verdecken nichts Wichtiges.
   - Korrigieren, bis alles sauber ist. Danach mit `PLAN=plan_yt.json` noch einmal.
8. **Rendern – seit 01.12. NUR HD + 30 FPS (Jonathan, Issue #50):** `SKALA=1.5 FPS=30` (1080×1920, 30 fps, Standard in `render.cjs`), z. B. `SKALA=1.5 FPS=30 block/teil_rendern.sh folge-NN plan_final.json frames 0 <Bilder>` (Bilder = Dauer × 30). Kodieren mit `FPS=30 block/kodieren.sh …`. Der folgende alte Absatz (SKALA=2, 60 fps) gilt nicht mehr.
   Alt: `SKALA=2 block/alles_rendern.sh <Bilder voll> <Bilder yt>` (anpassen auf `FOLGE`). **Ab 25.11. immer `SKALA=2`** (rendert 1440×2560, Qualitätstest 24.11.: deutlich schärfer als 720p, nach TikTok fast so gut wie 1440p mit 25 Mbit/s). 60 fps, dauert etwa doppelt so lange wie 720p.
   **Wichtig (25.11.):** Die Cloud-Umgebung schläft ein, sobald keine Aufgabe mehr läuft, und beendet dabei alle Prozesse (auch `setsid nohup`). Den Render deshalb als Bash-Aufgabe mit `run_in_background` und langer Zeitgrenze starten (nicht nur im Hintergrund abkoppeln) und erst nach deren Ende weitermachen. Nach Abbrüchen mit `WEITER=1` fortsetzen und vorher kaputte Bilder suchen (PIL öffnen, Größe 1440×2560) und per `LISTE=` neu rendern. 1440p läuft mit etwa 20–25 Bildern pro Minute (3 Teile).
9. **Ton:** `tonspur.py` der Folge mit `tonbib.Ton` (fester Song, Geräusche, Karten-Töne) und `T.mischen()` ohne `musik_laut` (Ausgabe „Abstand Stimme–Musik“ muss ≈ 18 LU sein, #70), für YouTube mit `PLAN=plan_yt.json STIMME=stimme_yt.wav MIX=mix_yt.wav`.
10. **Kodieren und prüfen:**
    - **Seit 29.11. immer `block/kodieren.sh`** (macht genau das, plus `tmedian` gegen Flackern, #48). **1080×1920, unter 100 MB** (GitHub-Grenze): `-vf scale=1080:1920:flags=lanczos -c:v libx264 -preset slow -crf 18 -maxrate <R> -bufsize <2R> -pix_fmt yuv420p`, dabei R = 8M bis 90 s, darüber R = 760 / Dauer in s (z. B. 110 s → 6.9M). Mehr Bitrate bringt nach TikTok nichts (Test 24.11.). Ton mit `block/lautheit.py` auf −14 LUFS, die Stimme bleibt unbearbeitet (Issue #41).
    - Kontaktbogen im Halbsekunden-Abstand ansehen.
    - Spracherkennung über die Mischung: Jede Zeile muss erkennbar sein. Werden Wörter verschluckt, Geräusche verschieben oder leiser machen.
11. **Veröffentlichen:**
    - Videos ablegen als `ausgabe/taeglich-block-bNN.mp4` (voll) und `ausgabe/taeglich-block-bNNk.mp4` (YouTube).
    - Einträge `block-bNN` und `block-bNNk` in `verlauf.json` anlegen: `titel`, `beschreibung` mit der Frage, 2 Hashtags, `kommentar_frage`, `antworten`.
    - Dann:
      ```
      TAEGLICH_TRAILER=<Attribution> python taeglich/veroeffentlichen.py block-bNN --max-dauer 120 --plattformen tiktok,instagram --insta-zeit <heute>T<12:00 oder 17:00 laut Test> --zeit <heute>T19:00
      TAEGLICH_TRAILER=<Attribution> python taeglich/veroeffentlichen.py block-bNNk --plattformen youtube --zeit <heute>T19:00 --yt-zeit <heute>T13:30 (Sa/So T11:00) --yt-konto storys4youytube
      ```
      **Neuer YouTube-Kanal ab 25.11. (Jonathan 24.11.):** Die neuen Folgen gehen auf den neuen Kanal. Er heißt `storys4youytube` (2. Zernio-Konto, verbunden am 24.11.). Fehlt er in `posten/konten.txt`, YouTube nicht planen, sondern Jonathan Bescheid geben.
      ```
      ```
    - Im Log von „Posts einplanen“ prüfen, dass alle Posts mit ✓ eingeplant sind.
12. **Sichern:** Alles committen und auf `taeglich` pushen, mit `[skip ci]` und den Attributionszeilen.

## Englische Blockstadt – zweiter englischer Post (Jonathan 24.11. abends)
**Gilt erst, wenn es mindestens einen zusätzlichen Gemini-Schlüssel gibt:** `env | grep -c "^GEMINI_API_KEY_6="` muss 1 ergeben.
Ohne zusätzlichen Schlüssel diesen Abschnitt überspringen (sonst reicht das Kontingent nicht, Rechnung in `quer/FORMAT-3D.md`).
Dann bekommen die englischen Konten täglich 2 Posts: das Nischen-Video (wie bisher) und die englische Blockstadt-Folge des Tages.
- **Wann:** im selben Lauf, nachdem die deutsche Folge geplant ist. Reicht die Zeit nicht, am nächsten Tag zuerst nachholen.
- **Text:** die Zeilen der deutschen Folge in natürliches amerikanisches Englisch übersetzen (gleiche Pointen, kurze Sätze),
  Ich-Erzählung, Mitmach-Frage A/B/C auf Englisch. In `zeilen_en.json` im Folgen-Ordner.
- **Text im Bild:** alle Schilder, Tafeln, Handy-Texte in der Szene mit `B.T({ de: "…", en: "…" })` schreiben (ab jetzt in jeder neuen Folge).
  Marken und Logos bleiben gleich.
- **Stimme:** `SPRACHE=en VERSUCHE=2` mit `stimme.erzeugen(zeilen_en, "en")` und `zusammen("en", …)` → Ordner `en/` (Puck, unbearbeitet, Issue #41).
- **Rendern:** `SPRACHE=en SKALA=2 PLAN=en/plan_final.json ORDNER=frames_en ./rendern.sh <folge>`, YouTube-Fassung ≤ 89 s ebenso mit `en/plan_yt.json`.
  Ton mit `tonspur.py` (PLAN/STIMME/MIX auf die englischen Dateien), kodieren wie oben, `lautheit.py`.
- **Veröffentlichen:** Eintrag `en` in `verlauf.json` (titel, beschreibung, hashtags, tags auf Englisch), dann
  `python taeglich/veroeffentlichen.py block-bNN --englisch --max-dauer 120 --plattformen tiktok,instagram --insta-zeit <heute>T23:00 --zeit <morgen>T00:30`
  und `… block-bNNk --englisch --plattformen youtube --zeit <morgen>T00:30 --yt-zeit <heute>T22:00`.
  Uhrzeiten (Berlin, ±30 min, seit 27.12., Issue #68): Instagram 23:00, YouTube 22:00, TikTok 00:30 (US-Nachmittag/Abend vor der US-Push-Sperre um 21 Uhr für 13–15-Jährige). Monatlich Publikumsländer prüfen; bei überwiegend UK/EU auf 19:00–20:30 vorziehen. (Vorher Instagram 19:00, YouTube 20:30, TikTok 03:30.)

## Aus der Wochenanalyse (Absprung-Analyse, jeden Samstag ergänzt – Jonathan 21.12.)

_Hier trägt der Samstagslauf die konkreten Änderungen ein (Sekunde, Zeile, Zahl → was die nächsten Folgen anders machen). Die neuesten Punkte gelten vor älteren._

**02.01.2027** (Bericht `taeglich/analyse/2027-01-02-woche.md`, TikTok-Kurven b25–b31 DE + EN, vidIQ-Analytics):
1. **Satz 2 = sichtbare Tat in höchstens 4 s, kein Vorhaben.**
   - Beleg: b28 sagt 4,3–10,4 s nur, was du vorhast („… ich will überall ein Eis essen, bevor Mama …“). Danach 4–6 s −11 Punkte, Instagram 136.
   - Gegenbeispiel: b31 „Mamas Vase zerbricht, ich drücke die Taste, und sie ist wieder ganz!“ → Instagram 1.255 (Abbruch 24,6 %), TikTok en 10 s 30 %.
2. **Erstes Bild und Satz 1 mit dir und dem Gegenstand der Regel, nie eine abstrakte Regel.**
   - Beleg: b26 („In meiner Stadt kannst du alles umtauschen.“) und b28 verlieren in den ersten 2 s 58–60 %.
3. **Keine Angst-Themen als Short.**
   - Beleg: b25 Atomkrieg: 2 s 57 %, dann 2–4 s −23 Punkte, Abschluss 7 % bei 87 s.
4. **Nie mit Ort + Jahr anfangen** (bestätigt, auch für Baugeschichten): b27/b30 verlieren 2–4 s −13/−16 (en −14/−17), b27 10 s nur 11 %, YouTube de 40 Aufrufe.
5. **`ausgang` in `verlauf.json` eintragen** (fehlt bei b19–b32, „nie 3× gleich“ nicht prüfbar).

**26.12.2026** (Bericht `taeglich/analyse/2026-12-26-woche.md`, TikTok-Kurven b19–b24 DE + EN):
1. **Geschichte: Bild zuerst, Jahr/Ort danach.**
   - Beleg: Zwischen 2 und 4 s verlieren die Geschichten −11/−14/−19 Punkte (b19/b24/b21), die anderen Folgen nur −7/−9/−10. Englisch ist gleich.
   - Die schlechteste Folge ist b21: „1944, Frankreich. Du bist zehn …“. Das Panzer-Bild kommt erst bei ~4 s.
   - So soll es klingen: „Vier Soldaten heben einen Panzer hoch, und du stehst daneben. Frankreich, 1944.“
2. **Keine Rückblende nach dem Hook.**
   - Beleg: b24 springt bei 6,6 s vom Hühner-Hook zurück zum Kaugummi am Zaun. Danach verliert sie 6–8 s −9 Punkte, auf Englisch liegt die 10-s-Bindung bei 9 %.
   - Die Geschichte läuft ab Sekunde 0 vorwärts.
3. **Satz 2 ist eine Tat oder ein Problem von dir, nie eine Zahlen-Erklärung.**
   - Beleg: b19 sagt bei 5,4 s „Sie ist 155 Kilometer lang. Seit 28 Jahren …“. Danach verliert sie 4–6 s −9 Punkte, der Instagram-Abbruch liegt bei 52,5 % (149 Aufrufe).
4. **Regel-Folgen: Vorteil für dich spätestens in Satz 2.**
   - Beleg: b23 nennt den Vorteil erst bei 9,6 s. Ergebnis: Instagram 319, TikTok en 10 s 19 %.
5. **Rollentausch Kind ↔ Eltern weiter vorn.**
   - Beleg: b20 ist die beste Folge der Woche (TikTok de 1.017, 10 s 31 %; YouTube de 3.776; Instagram de 1.445).
   - Die Länge bleibt bei höchstens 85 s. b21 hatte 86 s, am Ende waren nur noch 5 % dabei.
