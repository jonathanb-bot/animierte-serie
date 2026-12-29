# Baugeschichten Folge 1: „Das Museum mit den Rohren außen“ – genauer Plan (29.12.)

Kurzform hochkant 1080×1920, 30 fps, ca. 70 s. Regeln: `baugeschichten/FORMAT.md` (Issue #69).
Reihenfolge laut Jonathan (29.12.):
1. Das ganze Video **ohne Stimme** bauen (mit Untertiteln nach dem geplanten Text).
2. **Jede Sekunde ein Standbild prüfen** und nachbessern, bis alles passt. Danach noch einmal prüfen.
3. **Erst ganz am Ende die Stimmen**, ähnlich klingend wie im Vorbild.
4. **Musik und Hintergrundgeräusche schickt Jonathan als MP3.**

## 1. Fakt (geprüft)

Angelehnt an das **Centre Pompidou** in Paris (eröffnet am 31.01.1977):
- Alle Leitungen, Aufzüge und Rolltreppen liegen **außen**.
- Dadurch hat innen jedes Stockwerk **rund 7.000 m² ohne tragende Wände**, und die Säle lassen sich für jede Ausstellung frei aufteilen.
- **Farbcode:** Blau = Luft, Gelb = Strom, Grün = Wasser, Rot = Aufzüge und Rolltreppen.
- Kritiker nannten es „Raffinerie“, „Fabrik“ und „Notre-Dame der Rohre“. Heute ist es ein Wahrzeichen.

Quellen:
- centrepompidou.fr („Our building“, „Architectural secrets: colours / pipes“, „Structure et modules“)
- Dezeen (05.11.2019)
- NPR (22.02.2017)

**Was erfunden ist:** die Figuren, das Wettrennen, der Marmorpalast der Konkurrenz, der Wal und das geplatzte Rohr. Die Ursache stimmt trotzdem: Leitungen in Wänden sind schwer zu erreichen, und Säulen und Wände schränken die Säle ein. Der Schlusssatz nennt den echten Ort.

## 2. Figuren (2D, `baugeschichten/blender/figuren2d.py`)

| Figur | Aussehen | Rolle |
|---|---|---|
| **Du** | wilde braune Stachelhaare, grünes T-Shirt, Jeans, Bleistift hinter dem Ohr | jüngster Ingenieur, malt die Rohre bunt an |
| **Dein Chef** | Glatze mit grauem Haarkranz, großer grauer Walross-Schnurrbart, runde Brille, dunkelblauer Anzug, rote Fliege, Uhrkette | läuft lila an, am Ende stolz |
| **Rivale** | sehr groß und schmal, blonde Tolle, weißer Anzug, hellblaue Krawatte, rote Nelke | Chefingenieur des Marmorpalasts, lacht mit der Hand vor dem Mund |
| **Arbeiter** | gelber Bauhelm, orangefarbenes Hemd, braune Hose | Leiter, Presslufthammer |
| **Reporterin** | rote Bob-Frisur, beiger Mantel | hält die Zeitung hoch |
| **Kind** | rote Jacke, blaue Kappe | staunt über den Wal |
| **Menge** | 6 Varianten, je eine Grundfarbe | Eröffnung, Besucher |

## 3. Orte (Blender, alles aus Code)

1. **Platz in Paris:**
   - Kopfsteinpflaster mit leichtem Gefälle
   - ringsum helle Stadthäuser (6 Stockwerke, Balkone, graue Zinkdächer, Schornsteine)
   - Platanen, schwarze Laternen, Bänke, Tauben
   - Turmdrehkran an der Baustelle
2. **Unser Museum („Rohrmuseum“):**
   - Glaskasten mit weißem Stahlskelett außen (Säulen, Kreuzstreben)
   - rote Rolltreppenröhre im Zickzack über die Fassade
   - dicke blaue Luftrohre, grüne Wasserrohre, gelbe Stromrohre
   - weiße Lüftungsschlote auf dem Platz
   - Am Anfang sind die Rohre grau grundiert. Du malst sie bunt an (die Farbe wandert mit der Rolle).
3. **Marmorpalast der Konkurrenz:**
   - weiße Marmortreppe, Säulenhalle, Giebel mit Gold, Kuppel
   - zur Eröffnung: Bühne, rotes Band, Blaskapelle, Konfetti, Torte in Palastform
4. **Saal im Palast:**
   - Marmorwände, Säulen, Kronleuchter
   - das teuerste Bild im Goldrahmen
   - Wasser schießt aus der Wand, danach Presslufthämmer und das Schild „GESCHLOSSEN“
5. **Saal in unserem Museum:**
   - ein einziger riesiger Raum, Glaswand mit Blick auf den Platz
   - der blaue Wal hängt im Raum, Besucher stehen darunter
6. **Requisiten:**
   - Lastwagen mit 12 m langem blauem Wal
   - Zeitung „PARISER MORGEN – DIE ROHRFABRIK“
   - Hebebühne, Farbroller, Leiter, Werkzeugkasten

Licht: sonniger Tag, Ansicht „Standard“ (damit die Figurenfarben genau stimmen). Ziel-Helligkeit 0,58–0,68 (`farbcheck.py`).

## 4. Erzähltext und Einstellungen

Gelb = Schlüsselwort im Untertitel. Die Zeiten sind geplant und werden nach der Stimme angepasst.
Jede Einstellung hat eine Kamerabewegung.

| # | Zeit | Erzähler / Figur | Bild | Kamera |
|---|---|---|---|---|
| 1 | 0,0–3,3 | „Du hängst alle **Rohre** eines Museums nach außen. **Mit Absicht.**“ | Du auf der Hebebühne schraubt ein riesiges graues Rohr an die Glasfassade, Funken | tief von unten, fährt an der Fassade hoch |
| 2 | 3,3–6,3 | „Zwei Firmen bauen um die **Wette** ein Kunstmuseum.“ | Platz von oben: links unser Stahlskelett, gegenüber der Marmorpalast, zwei Kräne | Drohnenflug über den Platz |
| 3 | 6,3–9,6 | „Wer zuerst fertig ist, bekommt die **größte** Kunstsammlung der Stadt.“ | Banner „WETTBEWERB – DAS NEUE MUSEUM“ am Bauzaun, Bürgermeister zeigt einen Pokal | Fahrt am Banner entlang |
| 4 | 9,6–12,4 | „Du bist der **jüngste** Ingenieur auf der Baustelle.“ | Du mit Notizbuch zwischen großen Arbeitern mit Helmen, du grinst | Kreisfahrt um dich |
| 5 | 12,4–16,8 | „Und du malst sie an: **Blau** für Luft, **Gelb** für Strom, **Grün** für Wasser.“ | Farbroller fährt über die Rohre, die Farbe wandert mit (blau, gelb, grün), dazwischen eine rote Rolltreppenröhre | drei schnelle Fahrten entlang der Rohre |
| 6 | 16,8–19,0 | „Dann schaut dein **Chef** nach oben.“ | Chef kommt über den Platz, bleibt stehen, legt den Kopf in den Nacken | von hinten, dann Schwenk an der Fassade hoch |
| 7 | 19,0–21,6 | „Sein Gesicht wird **lila**.“ | Großaufnahme Chef: Kopf läuft lila an, Schnurrbart zittert | langsame Fahrt auf das Gesicht |
| 8 | 21,6–24,2 | Chef: „Warum hängt mein **Klo** an der Fassade?!“ | Chef zeigt mit dem Stock nach oben, Spucke fliegt | Halbnah, leichte Untersicht |
| 9 | 24,2–26,8 | Du: „Das ist nur das **Wasser**, Chef. Grün.“ | Du auf der Hebebühne, zeigt aufs grüne Rohr, verschmitzt | Gegenschuss von oben |
| 10 | 26,8–30,6 | „Gegenüber baut die Konkurrenz einen **Marmorpalast**. Alles versteckt in den Wänden.“ | Marmorpalast mit Säulen und Kuppel, Arbeiter mauern Rohre in die Wand ein | Kranfahrt die Treppe hinauf |
| 11 | 30,6–33,2 | Rivale: „Eine **Ölraffinerie**! Mitten in Paris!“ | Rivale auf der Palasttreppe lacht mit der Hand vor dem Mund, zeigt auf unser Museum | Halbnah, Fahrt seitlich |
| 12 | 33,2–36,8 | „Der Palast ist **zuerst** fertig. Mit Kapelle, Konfetti und Torte.“ | Eröffnung: rotes Band wird durchgeschnitten, Konfetti, Torte in Palastform, Menge jubelt | Kran über die Menge |
| 13 | 36,8–39,6 | „Die Zeitung nennt dein Museum: die **Rohrfabrik**.“ | Reporterin hält die Zeitung hoch, Schlagzeile „DIE ROHRFABRIK“ mit Zeichnung | Zufahrt auf die Schlagzeile |
| 14 | 39,6–42,6 | „Dann kommt die Kunst. Ein **Wal**. Zwölf Meter lang.“ | Lastwagen rollt mit riesigem blauem Wal auf den Platz, Kind staunt | Fahrt neben dem Lastwagen |
| 15 | 42,6–45,4 | „Beim Palast passt er nicht zwischen die **Säulen**.“ | Wal steckt zwischen zwei Säulen fest, Arbeiter schieben, Rivale schwitzt | frontal, kleiner Ruck beim Steckenbleiben |
| 16 | 45,4–49,0 | „Und im Winter platzt ein **Wasserrohr**. In der Wand. Hinter dem teuersten Bild.“ | Palastsaal, Wasser schießt rund um das Bild aus dem Marmor | Fahrt auf das Bild, Wasser spritzt Richtung Kamera |
| 17 | 49,0–52,0 | „Sie müssen den Marmor **aufstemmen**. Der Palast schließt.“ | Presslufthämmer, Marmorbrocken fliegen, Schild „GESCHLOSSEN“ an der Tür | Schwenk vom Hammer zum Schild |
| 18 | 52,0–54,4 | „Bei dir platzt auch ein Rohr.“ | Grünes Rohr außen an unserem Museum tropft | Zufahrt auf das Leck |
| 19 | 54,4–57,8 | „Ein Arbeiter steigt **außen** auf die Leiter. Das Museum bleibt **offen**.“ | Arbeiter auf der Leiter dreht am Rohr, drinnen gehen Besucher hinter der Glaswand weiter | seitliche Fahrt nach oben |
| 20 | 57,8–62,0 | „Und drinnen ist jedes Stockwerk ein **riesiger Saal**. Der Wal passt rein.“ | Saal im Museum: der Wal hängt im Raum, Besucher und Kind darunter | große Fahrt durch den Saal unter dem Wal |
| 21 | 62,0–64,6 | „Dein Chef ist plötzlich gar nicht mehr **lila**.“ | Chef und du vor dem Museum, Chef hebt den Daumen, beide lachen | Halbnah, Kreisfahrt |
| 22 | 64,6–70,0 | „So steht es heute in Paris: das **Centre Pompidou**. Rohre außen, damit drinnen Platz für Kunst ist.“ | Drohnenflug zurück: das bunte Museum, Platz voller Leute, Tauben fliegen auf | Rückwärtsflug nach oben |

Rund 205 Wörter, ca. 70 s. Ende ohne Aufruf, keine Endkarte (#11).

## 5. Untertitel

- 1–3 Wörter, weiß, sehr fett, dicker schwarzer Rand, Schlüsselwörter gelb (`#ffe14a`).
- Grundlinie bei ca. 70 % der Bildhöhe.
- Figurenzeilen in „…“.
- Ohne Stimme sind die Zeiten geschätzt (3,1 Wörter/s). Nach der Stimme werden die Untertitel wortgenau neu gesetzt.

## 6. Ablauf der Herstellung

1. Figurenblatt rendern und mit dem Vorbild vergleichen (erledigt, `figurenblatt.py`).
2. Welt bauen: `welt_paris.py`. Testbilder in kleiner Größe in der Cloud (EEVEE per Software).
3. Film: `film_museum.py` (22 Einstellungen, Figuren drehen sich immer zur Kamera).
4. Rendern auf dem iMac in Teilen (`~/storys-blender/museum/`), ca. 2.100 Bilder.
5. **Prüfung 1:** aus jeder Sekunde ein Bild (70 Bilder als Kontaktbögen), Fehlerliste, nachbessern, betroffene Einstellungen neu rendern.
6. **Prüfung 2:** wieder jede Sekunde. Erst wenn alles passt, weiter.
7. **Stimme zuletzt:** Erzähler mit Gemini in einer Stimme, die dem Vorbild nahekommt (männlich, warm, schnell, trocken), dazu Figurenstimmen für Chef, Rivale und dich. Stimme nie bearbeiten (#41). Untertitel neu takten.
8. Musik und Geräusche von Jonathan (MP3) einmischen, Lautheit prüfen, Endkontrolle.
