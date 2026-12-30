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
   - große Sandsteinplatten im Verband (warmes Beige, helle Fugen)
   - ringsum helle Stadthäuser (6 Stockwerke, Balkone, graue Zinkdächer, Schornsteine)
   - Platanen, schwarze Laternen, Bänke, Tauben
   - Turmdrehkran an der Baustelle
2. **Unser Museum („Rohrmuseum“):**
   - Glaskasten mit weißem Stahlskelett außen (Säulen, Kreuzstreben)
   - rote Rolltreppenröhre im Zickzack über die Fassade
   - dicke blaue Luftrohre, grüne Wasserrohre, gelbe Stromrohre
   - weiße Lüftungsschlote auf dem Platz
   - Am Anfang sind die Rohre grau grundiert. Du malst sie bunt an (die Farbe wandert mit der Rolle).
   - Innen: ein Geschoss ist ein doppelt hoher Saal ohne Stützen, weiße Fachwerkträger unter der Decke, blaue Luftrohre,
     Kunst (Farbfeld-Bild, gestapelte bunte Würfel, Bild mit Farbstreifen), Holzboden.
3. **Marmorpalast der Konkurrenz:**
   - weiße Marmortreppe, Säulenhalle, Giebel mit Gold, Kuppel, graues Pariser Zinkdach mit Gauben
   - zur Eröffnung: roter Teppich über die Treppe, rotes Band, Konfetti, Torte auf weißem Tisch
4. **Saal im Palast:**
   - rote Galeriewände (wie in alten Museen), Säulen aus hellem Marmor, Schachbrettboden creme/schwarz, Kronleuchter
   - das teuerste Bild im Goldrahmen
   - Wasser schießt aus der Wand, danach Presslufthämmer und das Schild „GESCHLOSSEN“
5. **Saal in unserem Museum:**
   - doppelt hoher Saal ohne Stützen, Glaswand mit Blick auf Paris
   - der blaue Wal hängt an drei Stahlseilen frei im Raum, Kopf schräg zur Kamera, Besucher und Kunst darunter
6. **Requisiten:**
   - Lastwagen mit 12 m langem blauem Wal
   - Zeitung „PARISER MORGEN – DIE ROHRFABRIK“
   - Hebebühne, Farbroller, Leiter, Werkzeugkasten

Licht: sonniger Tag, kräftig blauer Himmel, Ansicht „Standard“ (damit die Figurenfarben genau stimmen).
Ziel: Helligkeit 0,58–0,68, Sättigung 0,37–0,52 (`farbcheck.py`). Prüfrunde 4 gemessen (je Sekunde): V 0,63, S 0,38,
fast schwarz 0,4 %.

## 4. Erzähltext und Einstellungen

Gelb = Schlüsselwort im Untertitel. Die Zeiten sind geplant und werden nach der Stimme angepasst.
Jede Einstellung hat eine Kamerabewegung.

| # | Zeit | Erzähler / Figur | Bild | Kamera |
|---|---|---|---|---|
| 1 | 0,0–3,3 | „Du hängst alle **Rohre** eines Museums nach außen. **Mit Absicht.**“ | Haken = Vorgriff aufs Ergebnis: du auf der gelben Hebebühne schraubst an einem riesigen **blauen** Rohr, Funken | nah, fährt langsam heran |
| 2 | 3,3–6,3 | „Zwei Firmen bauen um die **Wette** ein Kunstmuseum.“ | Drohne hinter dem Marmorpalast (Zinkdach, Kuppel), dahinter unser Stahlskelett mit grauen Rohren und roter Röhre, zwei Kräne | Drohnenflug über den Palast auf das Museum zu |
| 3 | 6,3–9,6 | „Wer zuerst fertig ist, bekommt die **größte** Kunstsammlung der Stadt.“ | Banner „WETTBEWERB / NEUES MUSEUM“ am Bauzaun, Pokal in der Mitte, links dein Chef (böse), rechts der Rivale (stolz) | leichte Fahrt am Banner entlang |
| 4 | 9,6–12,4 | „Du bist der **jüngste** Ingenieur auf der Baustelle.“ | Du mit Notizbuch zwischen großen Arbeitern mit Helmen, du grinst | Kreisfahrt um dich |
| 5 | 12,4–16,8 | „Und du malst sie an: **Blau** für Luft, **Gelb** für Strom, **Grün** für Wasser.“ | Farbroller fährt über die Rohre, die Farbe wandert mit (blau, gelb, grün), dazwischen eine rote Rolltreppenröhre | drei schnelle Fahrten entlang der Rohre |
| 6 | 16,8–19,0 | „Dann schaut dein **Chef** nach oben.“ | Chef läuft ins Bild, bleibt stehen, sein Gesicht rutscht nach oben (Blick nach oben); über ihm die bunten Rohre und du winkend auf der Hebebühne | Untersicht, Kamera kippt vom Chef an den Rohren hoch |
| 7 | 19,0–21,6 | „Sein Gesicht wird **lila**.“ | Großaufnahme Chef: Kopf läuft lila an, Schnurrbart zittert | langsame Fahrt auf das Gesicht |
| 8 | 21,6–24,2 | Chef: „Warum hängt mein **Klo** an der Fassade?!“ | Chef zeigt mit dem Stock nach oben, Spucke fliegt | Halbnah, leichte Untersicht |
| 9 | 24,2–26,8 | Du: „Das ist nur das **Wasser**, Chef. Grün.“ | Du auf der Hebebühne, zeigt aufs grüne Rohr, verschmitzt | Gegenschuss von oben |
| 10 | 26,8–30,6 | „Gegenüber baut die Konkurrenz einen **Marmorpalast**. Alles versteckt in den Wänden.“ | Marmorpalast mit Säulen und Kuppel, Arbeiter mauern Rohre in die Wand ein | Kranfahrt die Treppe hinauf |
| 11 | 30,6–33,2 | Rivale: „Eine **Ölraffinerie**! Mitten in Paris!“ | Rivale lacht vor seiner Treppe und zeigt schräg nach oben auf unser buntes Museum im Hintergrund | Untersicht von der Palasttreppe, leichte Fahrt |
| 12 | 33,2–36,8 | „Der Palast ist **zuerst** fertig. Mit Konfetti und Torte.“ | Eröffnung: roter Teppich über die Treppe, Rivale schneidet oben das rote Band durch, Konfetti, Torte auf weißem Tisch, Menge jubelt unten | erhöht über der Menge, langsame Fahrt |
| 13 | 36,8–39,6 | „Die Zeitung nennt dein Museum: die **Rohrfabrik**.“ | Reporterin hält die Zeitung „PARISER MORGEN – DIE ROHRFABRIK“ hoch, hinter ihr die bunten Rohre | Zufahrt auf die Schlagzeile |
| 14 | 39,6–42,6 | „Dann kommt die Kunst. Ein **Wal**. Zwölf Meter lang.“ | Lastwagen rollt von links ins Bild und hält, der blaue Wal mit Gesicht schräg zur Kamera, Kind reißt erschrocken die Hände hoch | fast fest, kleine Fahrt |
| 15 | 42,6–45,4 | „Beim Palast passt er nicht zwischen die **Säulen**.“ | Wal steckt auf dem Rollwagen über der Holzrampe zwischen zwei Säulen fest, Arbeiter schieben, Rivale steht verlegen daneben | seitlich erhöht, kleiner Ruck beim Steckenbleiben |
| 16 | 45,4–49,0 | „Und im Winter platzt ein **Wasserrohr**. In der Wand. Hinter dem teuersten Bild.“ | Roter Galeriesaal: Risse um das Bild, vier Wasserstrahlen fallen in Bögen auf den Boden, Spritzer, Pfütze; der Rivale groß im Vordergrund erschrickt | leichte Fahrt auf das Bild |
| 17 | 49,0–52,0 | „Sie müssen den Marmor **aufstemmen**. Der Palast schließt.“ | zwei Arbeiter mit Presslufthämmern in der Pfütze an der Wand, dann Schild „GESCHLOSSEN“, der Rivale steht traurig daneben | Schwenk von den Hämmern zum Schild |
| 18 | 52,0–54,4 | „Bei dir platzt auch ein Rohr.“ | Grünes Rohr außen an unserem Museum tropft | Zufahrt auf das Leck |
| 19 | 54,4–57,8 | „Ein Arbeiter steigt **außen** auf die Leiter. Das Museum bleibt **offen**.“ | Arbeiter auf der Leiter dreht am Rohr, drinnen gehen Besucher hinter der Glaswand weiter | seitliche Fahrt nach oben |
| 20 | 57,8–62,0 | „Und drinnen ist jedes Stockwerk ein **riesiger Saal**. Der Wal passt rein.“ | doppelt hoher Saal ohne Stützen: der Wal hängt an Seilen frei im Raum, darunter Kunst und Besucher, ein Kind zeigt nach oben | tief, leichte Fahrt, ganzer Wal im Bild |
| 21 | 62,0–64,6 | „Dein Chef ist plötzlich gar nicht mehr **lila**.“ | Chef und du vor den bunten Rohren (gleiche Stelle wie Einstellung 6), Chef hebt den Daumen, beide lachen | Halbnah, Kreisfahrt |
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
5. **Prüfrunden:** aus jeder Sekunde ein Bild (70 Bilder als Kontaktbögen, Auftrag über den iMac-Arbeiter), Fehlerliste,
   nachbessern; vorher `rahmen_pruefen.py` (abgeschnittene Figuren) und Testbilder im Container. Runde 1–4 erledigt (29.12.):
   Runde 2 = Bildaufbau, Runde 3 = Bildaufbau geprüft, Runde 4 = Farben auf Vorbild-Werte, Saal, Gesten.
6. **Ganzes Video rendern** (2.100 Bilder + Untertitel), dann wieder jede Sekunde prüfen. Erst wenn alles passt, weiter.
7. **Stimme zuletzt:** Erzähler mit Gemini in einer Stimme, die dem Vorbild nahekommt (männlich, warm, schnell, trocken), dazu Figurenstimmen für Chef, Rivale und dich. Stimme nie bearbeiten (#41). Untertitel neu takten.
8. Musik und Geräusche von Jonathan (MP3) einmischen, Lautheit prüfen, Endkontrolle.

## 7. Stand 30.12. und Punkte für Fassung 3

**Fassung 2 ist fertig** (72,2 s, 2.167 Bilder, Stimme, Untertitel, fester Song leise #70) und an Jonathan geschickt.
Beim Prüfen in groß (jede Sekunde) gefunden, für eine Fassung 3 (Auftrag `museum-voll3` ist angehalten, bis Jonathan Ja sagt):

1. Einstellung 1: Geländer der Hebebühne läuft quer durch dein Gesicht; Funken sind weiße Würfel (sollen gelb/orange sein).
2. Einstellung 2: Himmel am Horizont mit senkrechten Streifen (HDRI unter dem Horizont) → ferne Stadt und Dunst.
3. Einstellung 3: Haare des Rivalen verdecken das „B“ von WETTBEWERB. Einstellung 4: ein Arbeiter steht genau hinter dir.
4. Einstellung 5: beim grünen Rohr verdeckt dein Kopf den Farbroller.
5. Palast: Marmoradern sehen wie Wellenlinien aus → Platten mit feinen, unregelmäßigen Adern.
6. Einstellung 14: Führerhaus des Lasters am Ende halb aus dem Bild; Farbgrenze am Wal gezackt, Maul unterbrochen.
7. Einstellung 16: Wasserstrahlen wirken wie Stangen → bewegte Tropfen auf Wurfbahnen. Pfütze eckig.
8. Einstellung 17: Hände liegen nicht am Presslufthammer; ein aufgebrochenes Loch mit Rohr würde die Pointe zeigen.
9. Einstellung 18: Tropfen kantig. Einstellung 19: Arbeiter halb vom blauen Rohr verdeckt → Kamera nach rechts.
10. Einstellung 20: ein Kind genau hinter dem anderen; Walseile enden scheinbar in der Luft; leere Decke.
11. Einstellung 22: Tauben fliegen durch die Gesichter.
12. Licht: Das HDRI bringt eine **zweite Sonne** mit (EEVEE zieht sie heraus) → doppelte Schatten, helle Flecken auf dem Platz.
    Abhilfe: Himmelswerte im Lichtzweig auf höchstens 8 begrenzen.
13. Video-Schritt des Arbeiters schreibt die Farben ohne Kennung (BT.601) → beim Kodieren auf BT.709 umrechnen und kennzeichnen.
14. Einstellung 6 (15,8–16,5 s): beim Hereinlaufen des Chefs scheint der Daumen als heller Punkt durch die Hose → in `figuren2d.py` behoben (30.12.), wirkt mit dem nächsten Rendern.
