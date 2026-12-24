# Vorbild „Dinge Erklärt – Kurzgesagt“: genaue Analyse von 3 Videos und Vergleich mit unseren Videos

Auftrag Jonathan (24.12.): „die Videos ganz genau analysieren und fast genauso auf unsere Videos als Test übertragen, 1 min … umfangreiche und sehr genaue Analyse, auf jedes Detail achten und am Ende Vergleich zu uns“.

| | Video A | Video B | Video C |
|---|---|---|---|
| Link | youtu.be/VAk-uyM8c0U | youtu.be/RTbQKDy-umg | youtu.be/1agiqlf3YIk |
| Titel | Das wahnsinnigste Bauprojekt der Geschichte | Der Pakt mit dem Speed Teufel | (Fett – „Fett ist das gefährlichste Organ“) |
| Länge | 12:27 | 12:05 | 10:42 |
| Thema | Geschichte (Operation Plowshare, Atombomben als Bagger) | Körper/Droge (Amphetamine) | Körper (Fett als Organ) |
| Was ich auswerten konnte | **nur Text** (630 Untertitel-Abschnitte); das Bild blockte YouTube hier mit einer Bot-Prüfung | Bild (90 Szenenbilder + 2-s-Raster der 1. Minute + 0,5-s-Raster) + Text (Untertitel von Hand) | Bild (50 Szenenbilder + 2-s-Raster + 0,5-s-Raster) + Text (über vidIQ) |

Bilder zum Nachsehen: `reports/bilder/kurzgesagt/` (v2 = Video B, v3 = Video C, `q06a` = unser q06 zum Vergleich, `*fein*` = alle 0,5 s).
Gemessen mit ffmpeg (Schnitte, Lautheit, Pausen) und aus den Bildern (Farbsättigung, Helligkeit). Alles ohne Messung ist als Beobachtung gekennzeichnet.

---

## 1. Messwerte

| | Video B | Video C | **unser q06** (1. Minute) | **unser w01** (Standbilder) |
|---|---|---|---|---|
| harte Schnitte pro Minute (Szenenwechsel > 25 %) | **4–9** (Ø 7,95 s pro Einstellung, Median 6,1 s) | **4–6** (Ø 12,5 s, Median 8,4 s) | **≈ 13** (20 Schnitte in 95 s) | ≈ 13 (eine Einstellung pro Zeile) |
| Schnitte in den ersten 30 s Inhalt | 6 | **0** (eine einzige fließende Fahrt) | 8 | 9 |
| Farbsättigung (0–1, Ø über das Video) | **0,63** | **0,71** | 0,33 | 0,41 |
| Helligkeit (0–1) | 0,59 | 0,73 | 0,61 | 0,54 |
| Lautheit gesamt | −15,8 LUFS | −15,5 LUFS | −14 LUFS (lautheit.py) | – |
| Stille > 0,35 s im ganzen Video | **4** | **3** | – (Musik läuft immer) | – |
| Sprechtempo | 147 Wörter/min im Hook, 126 im Hauptteil, 117 gesamt | ≈ 140 (geschätzt) | ≈ 168 | ≈ 168 (Zubenelgenubi) |
| Untertitel im Bild | **keine** | **keine** | ein großes Wort nach dem anderen | ebenso |
| Werbung | 0:00–0:22 **und** 10:50–11:50 | 3:32–4:42 | – | – |
| Aufruf „Abonnieren“ | nein | nein | Like/Abo-Satz bei 0:30 | Like/Abo bei 0:30 |

**Was die Zahlen heißen:** Kurzgesagt schneidet **halb so oft** wie wir, aber in jeder Einstellung bewegt sich die Kamera oder etwas verwandelt sich. Die Farben sind **etwa doppelt so satt**. Erzählt wird **langsamer** (126–147 statt 168 Wörter pro Minute). Die Musik setzt praktisch nie aus.

---

## 2. Die erste Minute, Sekunde für Sekunde

### Video C (Fett) – die stärkste erste Minute
| Zeit | Text | Bild | Technik |
|---|---|---|---|
| 0:00–0:07 | „Fett ist das gefährlichste Organ. **Ja, Organ.**“ | **Wir sind im Körper:** lila Fettzellen mit Gesichtern, eine orange Fettfigur taucht in der Mitte auf und grinst | Behauptung, die falsch klingt, wird sofort bestätigt. Erstes Bild = Ort des Geschehens, kein Titel |
| 0:08–0:13 | „steht oft für Faulheit oder Gier …“ | Frau auf dem Sofa mit Handy und Getränk, Kamera fährt zurück, Comic-Text „HAHAHA“ | Vorurteil des Zuschauers wird gezeigt, nicht erklärt |
| 0:14–0:19 | „… steuert und reguliert wichtige Abläufe“ | Fettfigur mit **Taktstock** dirigiert, um sie leuchtende Punkte | abstrakter Begriff = Figur mit Requisit |
| 0:20–0:27 | „Hast du aber zu viel …“ | Zellen ertrinken in gelbem Fett → Silhouette einer Frau, voller oranger Fetttropfen | Steigerung „zu viel“ als Bild, das Fett überflutet den Rahmen |
| 0:28–0:31 | „Mehr Adipöse als hungernde Menschen. **Ein riesen Erfolg.**“ | geteiltes Bild: „1 Milliarde Fettleibige“ (Essensberg) gegen „750 Millionen Hungerleidende“ (leerer Teller) → Konfetti, „WUUHUU!“, „HURRA!“ | **große Zahl gegen Zahl**, dann **Ironie im Bild**: Das Bild feiert, was der Text kritisiert. Quelle klein unten rechts („WHO, 2024“) |
| 0:32–0:35 | „viele Ideen zu den Ursachen …“ | Dreiteilung: **Stress / Gene / Mikrobiom**, jedes mit Etikett in einer runden Pille | Aufzählung = 3 Felder gleichzeitig, nicht 3 Szenen |
| 0:36–0:47 | „Millionen Jahre lang war die Nahrungssuche sehr aufwendig …“ | **eine Kamerafahrt ohne Schnitt:** Hand greift nach Frucht → Urzeitfrau hängt im Baum → greift → fällt, Comic-Wort **„CRASH“** baut sich Buchstabe für Buchstabe auf, Früchte fallen → landet im Busch und isst glücklich | Slapstick erklärt Evolution in 10 s. Jede Bewegung ca. 2 s, Kamera folgt nach unten |
| 0:48–0:51 | „plötzlich gab es Nahrung im Überfluss …“ | dieselbe Pose in modern: Frau auf Sitzsack, Pizzabote reicht durchs Fenster | **Bildreim:** dieselbe Haltung, anderes Zeitalter |
| 0:52–0:59 | „extra lecker, stark verarbeitet …“ | Roboterarme bauen einen Burger in der Luft zusammen, Ketchup, Senf | Herstellung als Maschine |
| 1:00–1:03 | „Unser Gehirn liebt's.“ | Riesengesicht mit Sternenaugen und Zunge vor einem glitzernden Burger | kurze Pointe + übertriebenes Gesicht |

### Video B (Speed) – ab 0:22 (vorher 22 s Werbung)
| Zeit | Text | Bild | Technik |
|---|---|---|---|
| 0:00–0:22 | Werbung (Kredit-App) | eigenes Maskottchen (roter Vogel) schwitzt vor Rechnungen → App → QR-Code | Werbung als Mini-Geschichte mit eigener Figur, Hinweis „Werbung“ klein unten rechts |
| 0:22–0:27 | „Amphetamine bringen dich durch brutale **Schichten**, ziehen dich durch öde **Lernsessions** oder lassen dich die Nacht **durchfeiern**.“ | 3 Bilder, je ca. 2 s, genau auf das Wort: Hände schneiden Gemüse → Buch unter Lampe → Hände auf der Party | **Dreierliste aus dem Alltag**, jedes Wort ein Bild |
| 0:27–0:33 | „schärfen den Verstand. Wir gaben sie **Soldaten** …“ | Riesenaugen (wach) → Soldat in Großaufnahme | Großaufnahmen von Gesichtern als Wucht |
| 0:33–0:38 | „… und **Kindern**, damit sie sich besser konzentrieren.“ | geteiltes Bild: Ausrüstung des Soldaten / Schulsachen des Mädchens | **Kontrast im selben Bild** |
| 0:38–0:44 | „Millionen Gehirne schneller, als die Evolution je plante.“ | Stillleben: Kristalle, Röhrchen, Pillen, Dose mit Etikett, Sechsecke unscharf im Hintergrund | Gegenstand statt Mensch |
| 0:44–0:51 | „In nur 15 Jahren … schnellste wachsende Drogenmärkte … nur Cannabis liegt davor.“ | **Diagramm zeichnet sich Linie für Linie** in der Reihenfolge des Satzes | Zahlen bekommen Bewegung und eine Rangfolge |
| 0:51–0:55 | „… helfen, der Realität zu entkommen.“ | U-Bahnhof: viele Menschen als flache türkise Schatten, Tauben, ein Verkäufer; vorn eine Frau mit Hund auf dem Boden → **alles wird dunkel, ein Lichtkegel bleibt auf ihr** | Fokus durch Abdunkeln statt Schnitt |
| 0:55–1:01 | „Doch anders als andere versprechen sie, uns die moderne Welt besser meistern zu lassen.“ | Scheinwerfer eines Zuges streift durchs Dunkel → **der Zug fährt durchs Bild**, in den Fenstern feiern Schatten | **Übergang durch ein Ding, das durchs Bild fährt** |
| 1:01–1:07 | „Warum sind sie so reizvoll, und was passiert im Körper?“ → Titel „Turbo fürs Gehirn“ | Gehirn als Figur mit Gesicht, dann Schrift | **offene Frage, dann Kapitel** |

### Video A (Atombomben) – nur Text
| Zeit | Text | Technik |
|---|---|---|
| 0:00 | „In den 1960ern wollten die USA Israel, Panama und Alaska mit hunderten Atombomben beschießen. **Alles für den Fortschritt.**“ | unglaubliche, aber wahre Behauptung + trockene Ironie in 3 Wörtern |
| 0:15 | „Kanäle graben, Häfen ausheben, Öl und Gas anzapfen. Das war Operation Plowshare. 20 Jahre lang …“ | Dreierliste + Name + Zahl |
| 0:30 | „… für eine **strahlende Zukunft**. In den heißesten Jahren des Kalten Krieges … **Bomben für den Frieden.**“ | Wortspiel (strahlend = glänzend / radioaktiv) wird am Ende wieder aufgenommen |
| 0:45 | „Alles begann mit dem brillanten Physiker Edward Teller …“ | **ein Mensch mit einem Ziel** trägt die Geschichte (Antiheld) |
| 1:00–1:45 | Spaltung gegen Fusion in 45 s; „Hiroshima wirkte wie kleine Böller“ | Erklärung kurz und mit Vergleich, den jeder kennt |

---

## 3. Spannungsaufbau über das ganze Video

**Gemeinsamer Bauplan aller drei Videos:**
1. **0:00–0:05 Behauptung, die falsch oder unglaublich klingt** („Fett ist ein Organ“, „Atombomben als Bagger“, „Speed als Werkzeug“). Kein Titel, kein „Hallo“. Das erste Bild zeigt sofort den Ort.
2. **0:05–0:30 drei konkrete Alltagsbilder oder -ziele** (Dreierliste), im Takt der Wörter.
3. **0:30–0:45 eine große Zahl mit Vergleich**, gern als Diagramm oder geteiltes Bild, oft mit **Ironie** (Konfetti zu einer schlechten Nachricht).
4. **0:45–1:00 „Aber …“**: die andere Seite („Fett nur als Feind zu sehen ist aber auch nicht fair“, „Doch anders als andere …“).
5. **≈ 1:00 offene Frage** („Wie wird unser Fettorgan so zerstörerisch, und was können wir tun?“, „Warum sind sie so reizvoll?“), **dann der erste Kapiteltitel** als Schrift.
6. **Hauptteil in 2–4 Kapiteln**, jedes beginnt mit einem Titel und endet mit Steigerung. B: Turbo → Crash → Meinung. C: Was ist Fett → zu viel Fett (Krieg im Körper) → Insulin (Explosion) → Heilung. A: Plan → Test 1 scheitert → Test 2 scheitert schlimmer → „Was wäre passiert“-Simulation → Ende.
7. **Steigerung durch Versuche, die schiefgehen** (A): „Der Countdown läuft. Alle hielten den Atem an. Und dann ein dumpfer Knall … **Doch etwas war Tellers Team entgangen.**“ Danach wird es schlimmer, nie besser. Wiederkehrender Satz: „Bro, nur noch eine Bombe.“
8. **Gedankenexperiment** (A: „Spulen wir zurück und sehen uns an, was passiert wäre … drei, zwei, eins, bumm“) – das spektakulärste Bild kommt kurz vor Schluss.
9. **„Stell dir vor, du …“-Szenen** (B: „Stell dir vor, du lernst für die Abschlussprüfungen. Jemand gibt dir eine Pille …“).
10. **Wende zum Guten oder zur Meinung** im letzten Sechstel (C: „Dabei verschwinden die meisten gefährlichen Effekte, sobald du es loswirst“, B: „Unsere Meinung nach der Recherche: …“).
11. **Schluss in höchstens 15 s**, ein ruhiger, starker Satz, oft ein Rückgriff auf den Anfang (A: „Nur noch eine Bombe für eine **strahlende Zukunft**“), kein Aufruf. C endet mit: „Hast du noch einen Schubs gebraucht? Hier ist er.“
12. **Werbung** kommt mit einem Überleitungssatz aus der Geschichte („jeder Körper ist anders, und das zeigt sich auch beim Schlafen“ → Matratze) und endet mit „**Und jetzt zurück** in deinen Körper. Biss für Biss.“

## 4. Erzähler und Sprache
- **Eine** ruhige, warme Männerstimme, nie hektisch, leicht amüsiert. Keine Figurenstimmen.
- **Du-Form überall** („dein Körper“, „du nimmst mehr Energie auf …“). Bei Geschichte (A) erzählt eine Stimme von außen mit „wir“ („als wir uns fast selbst ausgelöscht hätten“).
- **Kurze Sätze**, dazwischen **Ein- bis Drei-Wort-Pointen**: „Ja, Organ.“ „Nicht gut.“ „Erfolglos.“ „Echt unfair.“ „Genau.“ „Ein riesen Erfolg.“ „Nur so zur Sicherheit.“
- **Selbstironie**: „Okay, langsam klingt das wie Werbung.“ „Aber wir sind nicht die Gesundheitspolizei.“
- **Vergleiche, die jeder kennt**: „500 mal die Cheops-Pyramide“, „wie der Moment, bevor du einen unmöglichen Boss in einem Souls-Game besiegst“, „Hiroshima wie kleine Böller“.
- **Zahlen gerundet und mit Bild**: 4 bis 14 Stunden, 15 Jahre, 1 Milliarde gegen 750 Millionen, 40 % Immunzellen.
- **Fachwörter werden sofort übersetzt**: „Triglyzeride. Organische Batterien.“

## 5. Kulissen und Bildsprache
- **Viele Orte, jeder nur kurz**: In B kommen in der ersten Minute 10 Orte vor (Küche, Schreibtisch, Party, Gesicht, Soldat, geteilte Ausrüstung, Stillleben, Diagramm, U-Bahnhof, Zug).
- **Abstrakte Räume** für Begriffe: dunkles Violett mit weichem Verlauf, darin ein leuchtendes Ding (Fettfigur im Lichtkegel, Gehirn im Strudel, Pillen mit Sechseck-Bokeh). Für Erklärungen wird **keine Kulisse** gebaut.
- **Wenige Farben pro Bild**: meist 2–3 Farbfamilien, ein Hintergrund in einer Farbe, darauf ein Neon-Akzent (Türkis, Pink, Orange). Hintergrundmenschen sind **einfarbige Schatten** (B, U-Bahnhof).
- **Glanz und Licht als Bedeutung**: Was wichtig ist, leuchtet (Fettfigur, Burger, QR-Code), was verloren ist, wird grau.
- **Querschnitte und Röntgenblicke**: Körper-Silhouette mit leuchtendem Organ, Fettschicht als Scheibe.
- **Bildreime**: dieselbe Pose in Urzeit und heute (C), dieselben Figuren kommen wieder (B: Student, Koch, Partygirl, Kind mit Spiel).

## 6. Figuren
- **Begriffe werden Figuren mit Gefühl**: Fett (orange Tropfen mit großen Augen, dirigiert, weint im Lichtkegel, wird umarmt), Gehirn (Sternenaugen, steht im Regen, bekommt Risse), Herz (springt Seil, explodiert), Insulin („Armes kleines Insulin“, schreit „WAAAAH!“), Hormone (kleine Kugeln mit Augen).
- **Menschen als wiederkehrende Typen** mit einem Merkmal: Büromann mit Krawatte, Student am Schreibtisch, Koch mit Schnurrbart, Mädchen mit Party-Outfit, Kind mit Controller. Sie tauchen in mehreren Kapiteln wieder auf und zeigen die Folgen.
- **Maskottchen** (Vögel) nur in Werbung, Abspann und kleinen Hinweisen („Dieses Video gibt keinen medizinischen Rat“).
- **Gesichter sehr groß**: Augen bildfüllend, wenn es um Wachheit, Gier oder Angst geht.

## 7. Kamera, Schnitt, Bewegung
- **In jeder Einstellung läuft eine Bewegung**: langsame Fahrt, Neigung, Zoom oder Verwandlung (0,5-s-Raster: Baumszene 0:36–0:44 ohne Schnitt, Kamera neigt sich von der Frucht zur Frau und folgt dem Fall).
- **Übergänge statt Schnitte**: Ein Ding fährt durchs Bild (Zug), das Bild wird dunkel bis auf einen Lichtkegel, etwas verwandelt sich (Fett → Silhouette), oder die Kamera taucht in ein Objekt ein.
- **Rhythmus:** Im Hook ein Bild pro Satzteil (≈ 2 s), im Hauptteil 6–12 s pro Einstellung mit innerer Bewegung.
- **Physik und Slapstick**: Fallen, Aufprall, Früchte fliegen, Kristalle splittern. Jede Aktion hat Ausholen → Bewegung → Nachfedern.

## 8. Text im Bild
- **Keine Untertitel.** Text nur, wenn er etwas bedeutet:
  - **Etiketten in runden Pillen** (Stress / Gene / Mikrobiom, „Subkutanes Fett“, „Methamphetamin“),
  - **große Zahlen** mit kleiner Erklärzeile („1 Milliarde – Fettleibige“),
  - **Diagramme**, die sich im Takt aufbauen, mit Quellenhinweis unten rechts,
  - **Comic-Wörter** in Bogenschrift, die Buchstabe für Buchstabe erscheinen („CRASH“, „WAAAAH!“, „WUUHUU!“, „HURRA!“, „Puuuh!“, „Mehr!“-Sprechblasen),
  - **Kapiteltitel** als große Schrift im Raum („Was ist Fett?“, „Biss für Biss“),
  - **kleine Info-Blasen** für Nebenbemerkungen („Es gibt auch braune Fettzellen …, für dieses Video aber nicht wichtig“).

## 9. Ton
- Musik läuft **durchgehend** (nur 3–4 Stillen über 0,35 s in 12 min), elektronisch, weich, schwillt bei Enthüllungen an. Gesamtlautheit −15,5 bis −15,8 LUFS.
- Geräusche passen genau zur Bewegung (Aufprall, Splittern, Konfetti).
- Kurze **Pausen nach Pointen** (vor allem nach „Ja, Organ.“ und „Ein riesen Erfolg.“).

---

## 10. Vergleich mit unseren Videos (Querformat 3D q06/w01, Blockstadt)

| Punkt | Kurzgesagt | wir | Bewertung / Übernahme |
|---|---|---|---|
| **Hook** | unglaubliche Behauptung → 3 Alltagsbilder → Zahl → „aber“ → Frage → Kapitel bei 1:00 | Regel oder Geständnis → Vorschau („am Ende …“) → Like/Abo bei 0:30 → Handlung | **ähnlich stark**. Bei uns fehlen die **große Zahl mit Vergleich** und die **ausgesprochene Frage vor Kapitel 1** |
| **Erzähler** | ruhige Erwachsenenstimme, du-Form, langsam (117–147 W/min) | Junge in Ich-Form, schnell (≈ 168 W/min) | wir sind **ca. 20 % schneller** – für Erklärfolgen langsamer werden |
| **Pointen** | 1–3-Wort-Sätze, Ironie, Selbstironie | ähnlich (Bauplan: Bild widerspricht dem Erzähler) | passt, **öfter Mini-Pointen** einbauen |
| **Schnitt** | 4–9 Schnitte/min, Bewegung innerhalb der Einstellung | ≈ 13 Schnitte/min, eine Einstellung pro Zeile | **wir schneiden doppelt so oft** und bewegen innerhalb weniger → längere Fahrten, Übergänge mit Dingen |
| **Übergänge** | Ding fährt durchs Bild, Abdunkeln auf Lichtkegel, Verwandlung | harter Schnitt + Wisch | Zug-/Lichtkegel-Übergang ist in 3D leicht nachzubauen |
| **Farbe** | Sättigung 0,63–0,71, Neon-Akzente auf dunklem Violett | 0,33–0,41, Pastell, ruhiges Licht (Auftrag 22.12.) | **halb so satt**. Für den Test höher, für die Serie mit Jonathan entscheiden („nicht grell“ gilt) |
| **Kulissen** | viele kurze Orte + abstrakte dunkle Räume für Begriffe | wenige, aufwendig gebaute 3D-Orte, oft lange am selben Ort (q06: 40 s an der Haustür) | **abstrakten Raum** als neue Kulisse bauen (dunkler Verlauf, Lichtkegel, schwebende Dinge) |
| **Begriffe als Figuren** | Fett, Gehirn, Herz, Insulin mit Gesicht und Gefühl | Stars (Toni Toaster, Willi Wolke …), aber selten Begriffe | **viel öfter**: Gefühle, Organe, Zeit, Geld als Figur |
| **Menschen** | wiederkehrende Typen mit einem Merkmal | Familie + Stars + Leute | passt gut, wir haben mehr Persönlichkeit |
| **Text im Bild** | keine Untertitel, Etiketten, Zahlen, Diagramme, Comic-Wörter | große Wort-Untertitel, höchstens 8 Tafeln, kaum Diagramme | Diagramme und Pillen-Etiketten fehlen uns. **Untertitel** sind bei Shorts nützlich, im Querformat testen wir ohne |
| **Comic-Wörter** | CRASH, WAAAAH!, HURRA (Buchstabe für Buchstabe) | `M.ruf()` vorhanden, selten benutzt | sofort übernehmen |
| **Zahlen und Quellen** | groß, gerundet, mit Vergleich, Quelle klein unten rechts | Zahlen im Text, selten im Bild, keine Quellen | übernehmen (vor allem bei Wissenschaft und Geschichte) |
| **Ton** | Musik immer, schwillt bei Enthüllungen an, Pausen nach Pointen | fester Hintergrundsound, gleichmäßig, EXTRA-Pausen | Musik **nach Stimmung lauter/leiser** fehlt noch |
| **Ende** | ≤ 15 s, Rückgriff auf den Anfang, kein Aufruf | ≤ 15 s, Cliffhanger, kein Aufruf | gleich |
| **Werbung / Bitte** | Sponsor mit Überleitung aus der Geschichte | Like/Abo-Satz bei 0:30 | kein Handlungsbedarf |

**Die fünf wichtigsten Übernahmen** (Wirkung zu Aufwand):
1. **Weniger Schnitte, mehr Bewegung in der Einstellung** (Kamerafahrten über 2–3 Zeilen, Übergänge durch Dinge oder Lichtkegel).
2. **Begriffe als Figuren mit Gefühl** (das Thema der Folge bekommt ein Gesicht).
3. **Große Zahl mit Vergleich + Ironie im Bild** in den ersten 30 s.
4. **Abstrakter dunkler Raum mit Lichtkegel** als neue Kulisse für Erklärungen.
5. **Etiketten, Diagramme und Comic-Wörter** statt Wort-Untertiteln (im Querformat).

Was wir **nicht** übernehmen: Inhalte, Figuren und Zeichnungen von Kurzgesagt. Wir bauen nur Aufbau, Tempo und Techniken nach (wie in `quer/vorlagen.md`). Die Werbung entfällt.

## 11. Der 1-Minuten-Test
Ordner `block/test-kg01`: eigene Geschichte im genauen Aufbau der ersten Minute von Video C (Behauptung + „Ja, …“ → Alltagsbild → Begriff als Figur mit Requisit → „zu viel“ → Zahl gegen Zahl mit Konfetti-Ironie → Dreiteilung → Urzeit-Slapstick mit Comic-Wort → derselbe Bildreim heute → offene Frage → Kapiteltitel). Einzelheiten und Stand in `block/test-kg01/plan.md`.
