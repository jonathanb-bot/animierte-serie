# Farbe, Bildgestaltung, Kamera und Schnitt für animierte YouTube-Story-Videos (3D-Cartoon, 16:9 lang + 9:16 Shorts)

Hinweis zur Quellenlage: Zu Farbe, Kamera und Bildaufbau gibt es fast nur Lehr- und Blogmaterial (StudioBinder, No Film School, School of Motion, CG Channel), kaum Primärquellen von Studios. Zahlen zu Schnittfrequenz und Zuschauerbindung stammen von Creator-Blogs und kommerziellen Anbietern **ohne offengelegte Methodik**. Eine kontrollierte Studie, die die Schnittfrequenz als Ursache für bessere Zuschauerbindung belegt, habe ich nicht gefunden. Gut belegt ist nur der langfristige Rückgang der Einstellungslänge im Kino (Cutting et al.).

## Farbe: Palette, Wertkontrast Figur/Hintergrund, Sättigung, Farbskript, Stimmungsfarben, Grading

### Takeaway
Der Helligkeitswert (Value) ist wichtiger als der Farbton. Figuren müssen sich im Hell-Dunkel-Wert klar vom Hintergrund abheben. Pro Einstellung eine begrenzte Palette (ca. 60 % Grundfarbe, 30 % Zweitfarbe, 10 % Akzent), wobei der gesättigte Akzent auf das Wichtige gehört, meist die Figur. Ein Farbskript pro Kapitel legt die Stimmungskurve fest: gedämpft und dunkel bei Gefahr und Trauer, heller und bunter bei Freude, Kontrast und Komplementärfarben bei Konflikt.

### Cited Findings
- **60-30-10-Regel:** 60 % Grundfarbe (bestimmt Stimmung, hell oder dunkel), 30 % Zweitfarbe (ohne sie wirkt das Bild „flach und künstlich“), 10 % Akzent, der sparsam eingesetzt den Blick auf Schlüsseldetails lenkt (Beispiel: rote Akzente in „Mad Max: Fury Road“ vor Wüste und Himmel). Farben schon in Ausstattung und Requisiten planen, nicht erst im Grading. — [No Film School](https://nofilmschool.com/60-30-10-color-rule)
- Die Regel gilt auch für Motion Design, ist aber „keine exakte Formel, die man befolgen muss“. Kontrast entsteht auch über Wert und Sättigung einer Farbe. — [LottieFiles](https://lottiefiles.com/blog/tips-and-tutorials/color-theory-for-motion-design)
- Ein bewährtes Muster: neutrale, entsättigte Basis, durch die eine einzige gesättigte Farbe schneidet und den Blick fängt (aus einer Analyse zu Wes Anderson). — [Spotlight FX](https://spotlightfx.com/blog/wes-anderson-color-palette)
- **Farbskript:** Ein Planungswerkzeug der Vorproduktion, eine Folge kleiner Bilder, die die Palette jeder Szene vom Anfang bis zum Ende zeigt. Bei „Findet Nemo“ wird die Palette in dunklen Momenten gedämpft und in fröhlichen heller. Cruz Ramirez wurde gelb gefärbt, um gegen die dunklen Töne von Storm abzustechen. — [Baianat (Sekundärquelle)](https://baianat.com/articles/the-power-of-color-in-animation); Pixar nutzt Farbskripte, um den emotionalen Bogen und die Palette des Films zu planen. — [WKU Animation](https://people.wku.edu/joon.sung/edu/anim/3d/theory/color_anim.html)
- Dunklere Werte erzeugen Geheimnis, Gefahr und Spannung. Geringer Kontrast wirkt ruhig, hoher Kontrast spannungsgeladen. Konflikte lassen sich mit kontrastierenden Komplementärfarben einführen. Der Wert trennt Vorder-, Mittel- und Hintergrund, Randlicht (Rim Light) lässt Figuren vom Hintergrund abheben. — [Baianat](https://baianat.com/articles/the-power-of-color-in-animation); [Pixar-Lichtvortrag (Scribd, schwache Quelle)](https://www.scribd.com/document/53541658/PixarLightingLecture)
- **Wertkontrast:** „Der Unterschied der Werte hilft dem Auge, Elemente eines Bildes zu trennen.“ Elemente mit ähnlichem Wert werden schwer lesbar (Aquarium-Beispiel: fast gleiche Werte waren unleserlich, erst angepasste Werte machten jedes Teil erkennbar). Hohe Werte wirken leicht und offen, niedrige schwer und düster. — [School of Motion](https://www.schoolofmotion.com/blog/how-why-use-contrast-values-motion-design-tutorial)
- **Wertstruktur:** Szenen auf 3 Tonstufen bzw. 3–4 große Tonwechsel reduzieren und das Detail darin aufbauen. Wert-Tonarten: High Key (überwiegend hell), Low Key (überwiegend dunkel), Middle Key und High Contrast. — [Sessions College](https://www.sessions.edu/notes-on-design/looking-at-light-value-structures-2/); [GVSU Value Structure](https://faculty.gvsu.edu/KEISTERD/design_principles_art/value_structure.html)
- Die Silhouette der Hauptfigur darf vor komplexem Hintergrund nicht mit der Umgebung verschmelzen. — [BINUS DKV (Silhouette)](https://binus.ac.id/bandung/dkv/2025/11/04/the-power-of-silhouette-designing-readable-characters-in-motion/)
- Kurzgesagt: Eine Außenbeobachtung beschreibt die Kombination dunkler kosmischer Themen mit leuchtenden Farben (Neonlila, kräftiges Pink, warmes Gelb). Eine eigene Aussage des Studios zur Farbe habe ich nicht gefunden. — [livecounts.io](https://livecounts.io/blog/youtube/kurzgesagts-existential-hook-optimistic-nihilism-as-a-branding-strategy)

### Inferences
- Für die three.js-Engine: Pro Einstellung den Hintergrund in **einem** Wertbereich halten (z. B. Hintergrund im mittleren bis dunklen Bereich, Figur deutlich heller, oder umgekehrt) und automatisch prüfen. Dafür das Standbild in Graustufen umrechnen und die mittlere Luminanz der Figurmaske mit der des Hintergrunds vergleichen. Unter ~15–20 Prozentpunkten Abstand nachbessern. Diese Schwelle ist eine eigene Faustzahl, nicht aus den Quellen.
- Die gesättigten 10 % gehören auf Figur, Kleidung und das Handlungsobjekt. Hintergrund-Gebäude und Boden besser entsättigen (passt zur bestehenden Projektregel „dunkle, gedämpfte Farbwelt, Figuren bleiben warm“).
- Matschige Bilder entstehen, wenn alle Flächen mittlere Werte und mittlere Sättigung haben. Grelle Bilder entstehen, wenn mehr als der Akzentanteil voll gesättigt ist.
- Ein Farbskript pro Folge als Datenstruktur: pro Kapitel Grundfarbe, Akzentfarbe, Wert-Tonart (High/Low Key) und Kontraststufe. Spannungskapitel bekommen Low Key mit hohem Kontrast, Auflösung und Happy End High Key mit weichem Kontrast. Das deckt sich mit der Regel aus #56: Wirkung statt reiner Lichtstimmung, also Farbe als Erzählmittel und nicht nur als Leuchten.
- Rim Light bzw. Kantenaufhellung an Figuren hilft der Trennung vom Hintergrund und ist in three.js günstig umzusetzen (Fresnel-Term im Material oder ein zweites Richtungslicht von hinten).

### Gaps
- Keine belastbare Quelle mit konkreten Kontrastverhältnissen (z. B. Luminanzabstand Figur/Hintergrund) für Animation gefunden.
- Keine Primärquelle von Pixar zur Methodik des Farbskripts. Der Blender-Studio-Artikel zum Farbskript war nicht abrufbar (403).
- Keine Primärquelle zu Kurzgesagts Farbprozess.
- Keine konkreten Sättigungsgrenzen (z. B. maximale HSL-Sättigung) aus Quellen.

## Bildaufbau: Drittelregel, Führungslinien, Tiefenebenen, Gesichter, Kopfraum, Staging, sichere Bereiche 16:9 und 9:16

### Takeaway
Eine Idee pro Einstellung, klare Silhouette, Tiefe über Wertabstufung von Vorder-, Mittel- und Hintergrund. Bei 9:16 ein großer Teil des Bildes von der Oberfläche verdeckt: Untertitel ungefähr im Bereich x 162–918, y 288–1248 (bei 1080×1920) halten, Gesichter mittig.

### Cited Findings
- Staging in der Animation: Nahaufnahmen zeigen Details und Mimik, weite Einstellungen betonen größere Körpergesten. „Jede Pose sollte Teil des Erzählens sein“ (Pixar-Team für Kamera und Staging). — [Suchergebnis-Zusammenfassung, Animation-Staging-Notizen](https://michaelabrucknerblog.myblog.arts.ac.uk/?p=665); [Lynda: Staging a scene to tell a story](https://www.lynda.com/3D-Animation-tutorials/Staging-scene-tell-story/2811343/2924370-4.html)
- Der Wert trennt Vorder-, Mittel- und Hintergrund. — [Baianat](https://baianat.com/articles/the-power-of-color-in-animation)
- **9:16 sichere Bereiche (konservative Redaktionsempfehlung, keine Plattformvorgabe):** oben ca. 15 % (≈ 288 px), links und rechts 10–15 % (108–162 px), unten 25–35 % (480–672 px). Daraus ergibt sich eine Textbox von ungefähr x 162–918, y 288–1248. Untertitel im unteren mittleren Bereich oberhalb der Oberfläche, 1–2 kurze Zeilen, die längste Zeile weg von der rechten Bedienleiste. Gesichter nahe der Mitte mit Kopf- und Seitenraum. — [Reap](https://reap.video/blog/short-form-video-safe-zones)
- Andere Angabe: zentraler sicherer Bereich 984×1500 px. Wieder andere: oben 288, unten 672, links 48, rechts 192 px. Die Werte widersprechen sich, Google hat eine eigene PDF zu sicheren Bereichen veröffentlicht. — [Kapwing](https://www.kapwing.com/video-editor/youtube-shorts/safe-zone); [Google Universal Safe Zones (PDF)](https://services.google.com/fh/files/misc/universalsafezones-youtube.pdf)
- Bei Shorts ist der Abo-Knopf die auffälligste Einblendung, der Kanalname sitzt oben, Like, Kommentar und Teilen rechts unten. — [Suchergebnis-Zusammenfassung, u. a. Overseeros](https://www.overseeros.com/blog/youtube-shorts-safe-zone-guide)
- Gestaltungsregel beim Schnitt: Das Hauptmotiv über einen Schnitt hinweg innerhalb von ca. 10 % seiner vorherigen Bildposition halten, damit das Auge es nicht suchen muss. — [AIR Media-Tech](https://air.io/en/youtube-hacks/advanced-retention-editing-cutting-patterns-that-keep-viewers-past-minute-8)

### Inferences
- Für 9:16 (1080×1920 bzw. bei SKALA 1.5 entsprechend) Gesichter und Handlungsobjekt im Band y ≈ 25–60 % der Bildhöhe platzieren. Untertitel knapp oberhalb von 65 %, nicht im unteren Drittel (YouTube-Titel und Beschreibung liegen dort).
- Für 16:9 gilt klassisch die Drittelregel: Augenlinie auf das obere Drittel, Blickrichtung mit mehr Raum vor dem Gesicht (Lead Room). Diese Regel selbst ist hier aus allgemeinem Filmwissen und **nicht** gesondert aus einer abgerufenen Quelle belegt.
- Tiefenebenen in three.js: Vordergrund-Elemente (Zaun, Laterne, Busch) unscharf oder dunkler, Mittelgrund mit der Figur am kontrastreichsten, Hintergrund heller und entsättigt (Luftperspektive über Nebel oder `scene.fog`). Das gibt Tiefe, ohne auf reines Leuchten zu setzen.
- Hintergrundfiguren mit eigenen Tätigkeiten (Regel #56) sollten im Wert und in der Sättigung zurückgenommen sein, damit sie die Hauptfigur nicht übertönen.

### Gaps
- Keine konkreten Zahlen für Kopfraum (headroom) in Prozent gefunden.
- Keine Primärquelle mit verbindlichen Pixelwerten von YouTube selbst abgerufen (Google-PDF nur verlinkt, nicht gelesen).

## Einstellungsgrößen und Abdeckung: Totale, Halbnah, Nah, Reaktion, Über-die-Schulter, Insert, 180°-Regel

### Takeaway
Standardabdeckung: Master/Totale → Halbnah → Nah, dazu Über-die-Schulter, Reaktion und Insert. Beim Schnitt eine Größenstufe überspringen (Totale → Halbnah-Nah), nicht Halbnah → Halbnah. Die 180°-Achse halten, außer man will bewusst Verwirrung erzeugen.

### Cited Findings
- Grundabdeckung bei zwei Personen: Master oder Totale, halbnahe Einstellungen, Nahaufnahmen, Über-die-Schulter. Größen werden typischerweise in der Folge Totale → Halbnah → Nah geplant, damit sauber geschnitten werden kann und Spiel, Positionen und Raumgefühl erhalten bleiben. — [StudioBinder Film Coverage](https://www.studiobinder.com/blog/film-coverage)
- Abdeckung umfasst typischerweise Master, Nahaufnahmen, Über-die-Schulter und Inserts. Wichtige Requisiten und Details für Inserts extra abdecken. — [Fiveable](https://fiveable.me/production-ii/unit-12/directing-continuity-coverage/study-guide/RZwW41pcaGCmzCdW)
- Ein Insert wird meist aus der Sicht einer Figur gedreht und folgt ihrer Blicklinie. — [StudioBinder (Tag-Seite Insert Shot)](https://www.studiobinder.com/tag/camera-shots-pages/page/5/)
- Reaktionseinstellung: vom Hauptgeschehen weg auf die Reaktion einer Figur schneiden. — [Adobe](https://www.adobe.com/mena_en/creativecloud/video/discover/what-is-the-180-degree-rule.html)
- **180°-Regel:** Sie regelt die räumliche Beziehung zweier Figuren. Wer die Achse überquert, verwirrt die Zuschauer. Die Regel einzuhalten gibt Orientierung, sie zu brechen signalisiert Unbehagen. Zurücksetzen lässt sich die Achse über eine neutrale Einstellung (z. B. frontal auf der Achse). — [StudioBinder 180-Grad-Regel](https://www.studiobinder.com/blog/what-is-the-180-degree-rule/)
- Die Bewegungsrichtung eines Motivs sollte sich zwischen zwei benachbarten Einstellungen um höchstens 60–90° ändern. Eine Größenstufe überspringen (Totale → Halbnah-Nah). Halbnah → Halbnah wirkt wie ein versehentlicher Jump Cut. — [AIR Media-Tech](https://air.io/en/youtube-hacks/advanced-retention-editing-cutting-patterns-that-keep-viewers-past-minute-8)

### Inferences
- Für die Engine eine Einstellungsgrammatik: Jede Szene beginnt mit einer Orientierung (Totale, ca. 2–4 s), danach wechseln Halbnah und Nah. Bei jedem wichtigen Ereignis ein Reaktionsbild (Nah auf das Gesicht der Hauptfigur oder einer Hintergrundfigur), bei Objekten ein Insert. Das setzt die Vorgabe „einzelne Bewegungen und Reaktionen jeder Figur“ aus #56 filmisch um.
- Eine Prüfung im Drehbuch bzw. Renderer: Zwei aufeinanderfolgende Einstellungen mit gleicher Größe **und** ähnlichem Winkel (< 30° Unterschied) als Warnung melden. Kamerapositionen pro Szene auf eine Seite der Achse zwischen den beiden Hauptfiguren beschränken.
- Menschenmengen (Regel #49): in der Totale sichtbar aufbauen und danach mit Reaktions-Nahaufnahmen einzelner Personen aus der Menge auflösen.

### Gaps
- Keine Quelle mit empfohlenen Anteilen der Einstellungsgrößen (z. B. % Totale / % Nah) für YouTube-Animation gefunden.

## Kamerabewegung: Push-in, Dolly, Orbit, Reißschwenk, Handkamera, Easing, Brennweite/FOV

### Takeaway
Kamerabewegungen motiviert, langsam, gerade und mit Easing (sanft anfahren, gleiten, sanft abbremsen). Die Kamera soll Gewicht haben und der Aktion leicht hinterherlaufen. Push-ins auf die Augen. Weitwinkel für Raum und Einsamkeit, längere Brennweite für Nahaufnahmen, Spannung und das Gefühl, beobachtet zu werden. Die Brennweite innerhalb einer Sequenz nicht zu oft wechseln.

### Cited Findings
- Arem Kim (Senior Layout Artist, Sony Pictures Imageworks): Echte Kameraleute können Bewegungen nicht vorhersehen, deshalb wirkt CG natürlicher, wenn die Kamera ein paar Frames hinter der Aktion herläuft. Eine Kamera ohne Masse wirkt mechanisch oder schwerelos. Push-ins auf die Augen richten, denn ein Push auf den Mund oder einen anderen Körperteil zieht die Aufmerksamkeit dorthin. — [CG Channel, 10 Tipps zu CG-Layout (über Suchergebnis, Seite selbst 403)](https://www.cgchannel.com/2018/10/10-essential-tips-to-improve-your-cg-layout-work/)
- Ease-in heißt langsam starten und beschleunigen, längere Eases ergeben weichere Bewegungen. — [Toon Boom Storyboard Pro Doku](https://docs.toonboom.com/help/storyboard-pro-20/storyboard/camera/add-ease.html)
- Easing ahmt echte Kräne und Dollys mit Masse nach: aus der Ruhe beschleunigen, gleiten, sanft anhalten, nicht ruckartig auf Tempo springen. Langsame, gerade, ge-easte, motivierte Bewegungen mit klarem Motiv wirken am angenehmsten und professionellsten. — [Studio Matrx (Architektur-Visualisierung)](https://www.studiomatrx.org/students/architectural-visualization-rendering/camera-paths-and-walkthroughs)
- Einfaches Ease-in/Ease-out kann trotzdem unnatürlich wirken. Splines auf den Kamerawerten wirken besser. — [SketchUp-Forum](https://forums.sketchup.com/t/smooth-feathered-camera-movement/19313.md)
- **Brennweiten (Vollformat):** Weitwinkel 23–35 mm, Normal 35–55 mm, lang ab 55 mm, Tele ab ca. 70 mm. Weitwinkel übertreibt Abstände, eignet sich für Kulissen und Architektur, kann eine Figur nah und immersiv oder durch Kleinheit im großen Raum einsam wirken lassen. Tele komprimiert den Raum, der Hintergrund rückt an die Figur heran, das erzeugt Spannung, Intimität oder das Gefühl, beobachtet zu werden. Tele übertreibt seitliche Bewegungen und Wackeln. Für Porträt-Nahaufnahmen Tele bevorzugen (Gesicht unverzerrt). Weitwinkel-Nahaufnahmen wirken „mittendrin“, aber verzerren. Fischauge für komische Gesichter. — [StudioBinder Focal Length](https://www.studiobinder.com/blog/what-is-focal-length/)
- 85–135 mm sind für Nahaufnahmen üblich und natürlich. Ein Weitwinkel zieht das Publikum in die Szene, ein langes Objektiv beobachtet aus Distanz. — [Sirui](https://store.sirui.com/blogs/guides/the-science-of-close-up-shots-film-emotion-through-lenses); [PremiumBeat](https://www.premiumbeat.com/blog/filmmaking-conveying-emotions-with-lenses)
- Bei virtuellen Kameras ist die Brennweite eine stilistische Wahl. Eine studentische Animationsquelle warnt davor, die Brennweite innerhalb einer Sequenz zu oft zu wechseln, das mindert die Bildruhe. — [Suchergebnis-Zusammenfassung, UCP-Repository](https://repositorio.ucp.pt/bitstream/10400.14/43958/1/203443160.pdf)
- Starke Übergänge nur für Szenenwechsel, große Enthüllungen und emotionale Höhepunkte, dazwischen einfache harte Schnitte. — [AIR Media-Tech](https://air.io/en/youtube-hacks/advanced-retention-editing-cutting-patterns-that-keep-viewers-past-minute-8)

### Inferences
- **Umrechnung für three.js** (`PerspectiveCamera.fov` ist der vertikale Bildwinkel). Für 16:9 mit Vollformat-Sensorhöhe 24 mm gilt fov = 2·atan(12/f). Eigene Rechnung, keine Quelle: 24 mm ≈ 53°, 28 mm ≈ 46°, 35 mm ≈ 38°, 50 mm ≈ 27°, 85 mm ≈ 16°, 135 mm ≈ 10°. Daraus Faustwerte: Totale bzw. Kulisse 40–55°, Halbnah 25–35°, Nah und Reaktion 14–20°, Spannung und „beobachtet“ 10–15°.
- Für 9:16 bezieht sich der gleiche „Objektiv-Look“ auf die horizontale Breite. Der vertikale FOV muss dann größer sein: vFOV = 2·atan(tan(hFOV/2)·16/9). Sonst wirkt alles stark herangezoomt. Eigene Rechnung, in der Engine pro Format umrechnen.
- Easing in der Engine: Kamerafahrten mit einer Ease-in-out-Kurve (z. B. smoothstep oder kubisch) und einer Mindestdauer, Positionen über Catmull-Rom-Splines statt linear interpolieren. Den Blickpunkt 2–4 Frames hinter der Figur her nachführen (bei 30 fps also ~70–130 ms Verzögerung, gedämpfte Feder). Die Framezahl ist abgeleitet, Kim nennt nur „ein paar Frames“.
- Push-in langsam (z. B. 5–15 % näher über 2–4 s) auf das Gesicht bzw. die Augen bei Enthüllung, Entscheidung oder Gefahr. Diese Zahl ist eine eigene Faustregel, nicht aus Quellen.
- Handkamera bzw. Wackeln weglassen, weil die Projektregel „kein Kamera-Wackeln“ gilt. Tele würde das Wackeln ohnehin verstärken (StudioBinder).
- Orbit und Reißschwenk sparsam: Orbit für Enthüllung oder Szenenauftakt, Reißschwenk (whip pan) als Übergang zwischen zwei Orten. Diese Zuordnung stammt aus allgemeiner Praxis und ist nicht gesondert belegt.
- Wegen der Regel #49 („nichts ineinander, auch nicht während Kamerafahrten“): Kamerapfade mit Kollisionsprüfung gegen Gebäude und Laternen. Die Verzögerung beim Nachführen kann sonst durch Objekte schneiden.

### Gaps
- Kein Originaltext der 10 Layout-Tipps von Arem Kim abrufbar (403), nur die Zusammenfassung aus der Suche.
- Keine Quelle mit konkreten Tempo-Angaben für Kamerafahrten (z. B. Grad pro Sekunde bei Orbits).

## Tempo und Schnitt: Einstellungslänge, Schnitt in der Bewegung, visuelle Änderung alle paar Sekunden, Pattern Interrupts, Retention-Editing

### Takeaway
Shorts: eine visuelle Änderung etwa alle 2–4 s. Lange Videos: in den ersten ~30 s alle paar Sekunden, danach Rhythmus mit Wechsel aus ruhigen Phasen und Bursts, ein Re-Hook ca. alle 2 Minuten, nie 2 s Stillstand ohne Bewegung oder Ton. Die erste Minute muss das Versprechen von Thumbnail und Titel einlösen. Diese Zahlen sind Creator-Faustregeln ohne belegte Kausalität.

### Cited Findings
- **Kino-Daten:** Cutting, DeLong & Nothelfer (2010) haben 150 populäre Filme 1935–2005 untersucht, spätere Arbeiten 160 Filme 1935–2010: Die Einstellungen werden kürzer. Sekundärberichte nennen 8–10 s in den 1960ern gegenüber 3–4 s im Jahr 2005. Eine andere Zusammenfassung (Wired/NYFA) nennt 12 s 1930 und 2,5 s heute. Die Zahlen widersprechen sich, die Originalarbeit nennt den Trend. — [PMC (Cutting et al.)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803); [NYFA](https://www.nyfa.edu/student-resources/the-evolution-of-film-over-time-a-brief-history/); [SBS](https://www.sbs.com.au/whats-on/article/hollywoods-secret-formula/el6oxpqmo)
- Animationsfilm „Tokyo Godfathers“: rechtsschiefe Verteilung der Einstellungslängen mit Modus bei 2 s, ähnlich wie „Interstellar“. Der Mittelwert der Einstellungslänge (ASL) kann täuschen, wenn viele kurze und wenige sehr lange Einstellungen gemischt sind. — [Cinemetrics](https://cinemetrics.uchicago.edu/article/616e7ecc-7915-4768-b84d-7dec79aa77c2)
- **Shorts:** Gut laufende Shorts haben einen Schnitt alle 2–4 s. Eine „Analyse von 5.000 faceless Shorts“ meldet 82 % Zuschauerbindung bei einem Szenenwechsel alle 2–3 s, besser als bei Wechseln alle 6 s und mehr. Die Methodik ist nicht offengelegt. — [Opus](https://www.opus.pro/blog/ideal-youtube-shorts-length-format-retention); [Fluxnote](https://fluxnote.io/guides/faceless-shorts-retention-tips-2026)
- „3-Sekunden-Regel“: etwa alle 3 s schneiden oder visuell etwas ändern, durchschnittliche Clip-Länge ca. 4 s im analysierten Beispiel. — [Amemoto Editors](https://amemotoeditors.beehiiv.com/p/editbreakdown-2-answer-the-public)
- Gegenstimme: Eine Fallstudie hob die 2-Sekunden-Bindung von 62 % auf 84 % allein durch einen anderen Hook, ohne die Schnittfrequenz zu ändern. Der Hook wirkt womöglich stärker als die Schnittfrequenz. — [Telegram HookConfessions (anekdotisch)](https://t.me/s/HookConfessions/11)
- **Lange Videos (AIR, kommerzieller Anbieter, Methodik nicht offen):** In den ersten 30 s alle 10–15 s schneiden. Ein Pattern Interrupt (Kamerawechsel, Musikabbruch, Soundeffekt) bei 25–35 s. Minute 0–3 eine visuelle Änderung alle 10–20 s, Minute 3–7 alle 25–40 s. Ab Minute 8 ruhig mit kurzen Energiestößen. Burst-Sequenzen mit 5–10 schnellen Schnitten alle 2–3 min. Ein Re-Hook (Frage, Teaser, Interrupt) etwa alle 2 min. Die Kernprämisse alle 2–3 min wieder aufgreifen. Etwa 2 s ohne Bewegung oder Ton wirken wie das Ende des Videos. ~1 s fast Stille vor einem großen Szenenwechsel. Musik vor einer großen Enthüllung kurz aussetzen. Musikwechsel bei Handlungswechsel statt einer Schleife. Ruhige Musik bei −20 bis −25 dB unter der Stimme, 60–80 BPM, Aufbau bei −8 bis −12 dB, 100–120 BPM. Die letzten 30 s straff halten. — [AIR Media-Tech](https://air.io/en/youtube-hacks/advanced-retention-editing-cutting-patterns-that-keep-viewers-past-minute-8)
- Für lange Videos nennt eine Tabelle Schnitte alle 8–15 s. Eine andere Quelle rät, in der Eröffnung alle 10–15 s visuell etwas zu ändern (Winkel, Zoom, B-Roll, Text). YouTube selbst betont laut Zusammenfassung, dass Schnitte zu Publikum und Geschichte passen sollen, ohne universelle Formel. — [Suchergebnis-Zusammenfassung, u. a. Backlinko](https://backlinko.com/hub/youtube/retention); [Search Engine Land](https://searchengineland.com/guide/audience-retention)
- **MrBeast-Produktionsleitfaden (2024 geleakt, Echtheit laut Rosanna Pansino von 4 Mitarbeitern bestätigt, offiziell nicht bestätigt):** Die erste Minute muss Aufmerksamkeit fangen und zeigen, dass das Versprechen des Thumbnails eingelöst wird. 21 von 60 Mio. Klicks in der ersten Minute zu verlieren gilt als „recht gutes Ergebnis“. Minute 1–3, 3–6 und 6–Ende haben jeweils eigene Aufgaben. „Wow-Faktor“ früh: Beim Video „100 Days in the Circle“ wird nach 30 s ein Haus per Kran hereingehoben, statt es langsam einzuführen. Die durchschnittliche Wiedergabedauer ist die Schlüsselkennzahl. — [Simon Willison](https://simonwillison.net/2024/Sep/15/how-to-succeed-in-mrbeast-production/); [Originaldokument (gwern.net PDF)](https://gwern.net/doc/economics/advertising/2024-mrbeast-howtosucceedinmrbeastproduction.pdf); [Passionfruit](https://passionfru.it/?p=81151); [Creator Handbook (Echtheit unbestätigt)](https://www.creatorhandbook.net/leaked-document-allegedly-reveals-mrbeasts-secrets-to-youtube-success-the-key-takeaways/)
- Beim Schnitt auf Atemzug schneiden, nicht mitten im Wort oder mitten in einer Geste. — [AIR Media-Tech](https://air.io/en/youtube-hacks/advanced-retention-editing-cutting-patterns-that-keep-viewers-past-minute-8)

### Inferences
- Querformat 3D (8–12 min), abgeleitet: Einstellungslänge im Schnitt ~3–6 s. In den ersten 60 s eher 2–4 s mit dem „Wow-Bild“ (das stärkste Motiv aus dem Thumbnail) innerhalb von ~30 s. Pro Kapitel 1 Burst-Sequenz (5–10 Schnitte à 1–2 s) am Höhepunkt. Eine Einstellung nie länger als ~8–10 s ohne inneren Wechsel (Kamerafahrt, neue Figur tritt ein, Reaktion). Ein Re-Hook bzw. Cliffhanger etwa alle 2 min und an jeder Kapitelgrenze, passend zu #56 und #58 (Spannendes kurz vor den gemessenen Absprungstellen aus `quer/analyse/retention.md`).
- Blockstadt-Shorts (9:16): Einstellungen 1,5–3 s, eine sichtbare Änderung mindestens alle 2–3 s. Das passt zur bestehenden Regel „alle 8–12 s Steigerung“ als Handlungsebene darüber.
- Weil Animation hier prozedural ist, lässt sich ein „Innenschnitt“ ohne echten Schnitt erzeugen: Push-in, Wechsel des Blickziels oder eine Reaktion einer Hintergrundfigur zählen als visuelle Änderung. Das ist günstiger als neue Kulissen.
- Schnitt in der Bewegung (cut on action): Schnittpunkt in die Mitte einer Geste der Figur legen (Arm hebt sich in Einstellung A, endet in B). Das ist allgemeine Schnittpraxis und widerspricht scheinbar AIRs „nicht mitten in der Geste“. AIR meint Sprecheraufnahmen, für Animation gilt die klassische Regel. Im Bericht als Spannung kennzeichnen.
- Musikregeln aus AIR (Musik vor der Enthüllung aussetzen, ~1 s Fast-Stille vor großen Wechseln) passen zu `block/tonbib.py`. Die Stimme bleibt laut #41 unangetastet, nur die Musik wird angepasst.

### Gaps
- Keine Pixar- oder YouTube-Animationskanal-spezifischen ASL-Werte gefunden.
- Kein verifizierter Kausalnachweis, dass höhere Schnittfrequenz die Zuschauerbindung bei Animation erhöht. Alle Zahlen sind Creator- oder Anbieter-Faustregeln.
- Der livecounts-Artikel zu MrBeasts „Pattern Interrupts alle 4 Sekunden“ war nicht abrufbar (404). Die „4-Sekunden“-Zahl ist daher nicht belegt.
- Die Seiten 6–10 des MrBeast-Dokuments (genaue Aufgaben von Minute 1–3, 3–6) habe ich nicht im Volltext gelesen.
