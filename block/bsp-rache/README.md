# bsp-rache – Nachbau 1:1 der ersten Minute von YouTube `BQgftxQ0l5U` (Jonathan 24.12.)

Auftrag: „einmal die erste Minute aus dem Video 1 zu 1 in deren Stil nachbauen, so gut wie möglich“. Das Video selbst ließ sich nicht laden;
Inhalt, Schnittfolge und Stil kommen aus drei Gemini-Analysen (0:00–1:05 gesamt, 0:00–0:30 und 0:30–1:05 sekundengenau).

- Ausnahme von der Regel „Handlung von Vorbildern nie 1:1“, weil Jonathan es ausdrücklich so wollte. Nicht so veröffentlichen: Es ist eine fast genaue Kopie eines fremden Videos.
- Erzähltext ins Deutsche übertragen (Original englisch, Du-Form), `zeilen.py`: `ART = "ernst"` → Erzähler Charon, Musik `geschichte.wav` (episch) bis zum Match-Cut, dann `ernst.wav` (düster), weich übergeblendet (`tonspur.py`).
- Zeitleiste wie im Original (`zeitplan.py`, Stimme nur verschoben, nie bearbeitet #41): Stille im Dschungel, 13 s Jagd ohne Worte nach „Das hier ist es.“, Schwarzblende vor der Insel. 67,7 s.
- Stil wie im Vorbild: 2D-Figuren mit Kontur und harten Schatten (`B.Fg.comic()`) in stilisierten 3D-Kulissen, kühle Blau-/Türkis-Nacht mit Cyan-Leuchten, Rückblende warm (Lampions), keine Untertitel, ~40 harte Schnitte (meist ~1 s).
- Hauptfigur stark vereinfacht wie im Vorbild (aschgrau-weißer Kopf, Punktaugen, Glatze, schwarzer Bart, gelbes Top, graue Hose), vor zehn Jahren ohne Bart; die vier Freunde realistischer (Blonder im weißen Anzug, Muskelprotz, Rotschopf mit Brille, Dunkler mit Kapuze).
- Bausteine nur für diese Folge in `rache.js`: Schwarm kleiner Leucht-Skorpione (Instanzen), Riesen-Roboterskorpion (hoher Stand, Beine bis zum Boden, Leuchtstreifen auch am Bauch, Posen `gang/schere/arm/spreiz/hoch/schlag`), Küste mit Portal-Wirbel, Schiff „THE GOOD COMPANY“ mit Lampions, Regen, Insel, Weinglas, Polaroids (Gesichter, „für immer“, Schiff für $48.000, Anstoßen).
- Dschungel = Cu-Chi-Set (`dschungel.js`) mit ausgeblendetem Dorf: die Lichtung ist der Schauplatz, dichte Palmenwand ringsum, Schneise für den Riesen (nichts steckt in ihm).
- Wichtig bei 2D-Figuren: `Fg.handPos` hängt an der Kamera (Pappfigur dreht sich zu ihr). In jeder Einstellung zuerst die Kamera stellen, dann Dinge an Hände hängen (`kamDann`, `aufStrahl` in `szene.js`).
- Lautheit −18,3 LUFS statt −15: Die Charon-Stimme hat sehr hohe Spitzen (−1 dBFS bei −20,6 LUFS), lauter ginge nur mit Begrenzer auf der Stimme (verboten, #41).
- Rendern: Workflow „Querformat 3D rendern“, folge=bsp-rache, format=quer, stueck=6. Lokal ist der Comic-Look zu langsam für Standbilder → zum Prüfen in `szene.js` vorübergehend `// COMIC` vor `B.Fg.comic();` setzen.
