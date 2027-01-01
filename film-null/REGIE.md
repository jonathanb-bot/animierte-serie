# Regieplan

Vorschläge. Wer etwas Stärkeres findet, das zur Zeile passt, nimmt das. Fest sind Text, Plätze, Anschlüsse und die Motive.
**Motive:** der eine Finger (109, 403–405, 711, 718) · der Chip, der fällt (110) · Essen als einziges Ziel (112, 215–218, 311, 319) · die Uhr (311, 406) · „Abgelehnt“ = alles steht still (109, 308, 710, 714, 718), **bis es einmal nicht klappt (809–811)** · rotes Fenster nur für Kael (219, 811) · der schwarze Splitter (815 → 907) · Kaels Null-Zeichen auf dem Hoodie (am Ende dasselbe Zeichen in der Inschrift, 915).
**Kael:** immer schwarzer Hoodie, auch in der Schule. Kapuze **ab** in 1–4 und 501–511, **auf** von 512 bis 706, dort nimmt er sie ab, danach ab bis zum Schluss. Uhr am linken Handgelenk. Ab 508 trägt er Leons weißen Rucksack auf dem Rücken (`rucksack(k.rumpf, (0, 1.0, 1.15), (.78, .78, .82), .95, (0, 0, pi))`), ab 618 hat ihn Mira (danach liegt er neben ihr).

## 1 Eine zerstörte Welt · `k01.py` · `W.stadt()`, `Monster(4.5)` bei (0, 0, 0), Kael auf dem Auto (`sitz`, ort z −.42 wegen Sitzhaltung)
- **101** Erstes Bild des Films, sofort stark: Kamera rast tief über gefallene Kämpfer (`Publikum(…, art='kaempfer', liegen=True)`, mindestens 40 sichtbar, dazu Schwerter im Asphalt) auf das Monster zu, es richtet sich auf, sechs Augen gehen an. 2–3 Einstellungen.
- **102–103** Untersicht, Kopf gegen den roten Himmel, Maul folgt der Stimme, Glut im Schlund. Gegenschnitt auf besiegte Kämpfer mit zerbrochener Waffe. Arme weit bei „Menschheit“.
- **104** Ganz nah: eine Hand raschelt in der KRÄSH-Tüte. Schnitt: ein Monsterauge zuckt zur Seite.
- **105** Kael groß, Handy am Ohr, Chips im Schoß, das Monster riesig und unscharf hinter ihm (Muster: Probe 21).
- **106** Totale von der Seite: das Monster dreht sich, die Straße bebt, Kael winzig, isst.
- **107** Maul füllt das Bild, Faust schlägt neben ihm in die Straße.
- **108** Glut sammelt sich im Maul → Strahl (`Energiestrahl`) reißt die Straße auf, Häuser kippen (`w['haeuser'][i].rotation_euler`), Brocken, Druckring, Kaels Haare wehen, Licht wächst über sein gelangweiltes Gesicht. Er schluckt, hebt **einen** Finger. 5–6 kurze Schnitte.
- **109** Nah auf Finger und Gesicht, Strahl direkt vor der Fingerspitze. Auf dem Wort ist er **weg**.
- **110** Totale, vollkommen still, hängende Staubflocken. Der eine Chip fällt aufs Autoblech.
- **111** Das Monster weicht zurück, alle sechs Augen weit, schaut auf seine eigenen Hände.
- **112** Er fischt den nächsten Chip heraus, schaut nach oben (überlegt), „Rang F.“ trocken in die Kamera, beißt ab.
- **113** Hart auf Schwarz, `karte('DREI TAGE ZUVOR')`, leises Flackern, am Ende helles Aufblitzen zum Arenahimmel.

## 2 Die Erweckung · `k02.py` · `W.arena()`
- **201–204** Erzähler. Eigene Bilder aus dunklem Raum mit Goldlicht oder kleinen Sets: Geburtstagskuchen mit 16 Kerzen, aus der Flamme wird Magie in der Hand · Lichtraster des Systems tastet viele Gesichter ab, goldenes Fenster · Rang F (jemand lässt einen Löffel einen Zentimeter schweben, ist stolz) gegen Rang S (Umhang, Blitz) · SSS: eine Silhouette vor einem zerspringenden Gebirge. Ränge als große leuchtende Buchstaben erlaubt (System).
- **205** Flug über das volle Rund zum Kristall. **206** Lehrer mit ausgebreitetem Arm, Publikum dahinter.
- **207** Leon durch den Mittelgang, Hand durchs Haar, Mädchen jubeln, Freunde klatschen. Hand auf den Kristall.
- **208** Lichtsäule, Arena bebt (Muster: Probe 24), Haare und Umhänge wehen, Himmel reißt auf.
- **209** Goldenes Fenster RANG S / SONNENHERRSCHER, riesig über der Bühne. **210** Lehrer verliert fast die Brille. **211** Leon geht, ohne sich umzusehen, `smirk`.
- **212** Lehrer, dann Stille: leere Bühne, ein Blatt weht. **213** Gesicht des Lehrers füllt das Bild. **214** Letzte Reihe (`platz(8, pi*.35)` o. ä.), Kael schläft an der Schulter eines fremden Mitschülers, schreckt hoch. **215** verschlafen, Sandwich in der Hand.
- **216** Lachendes Publikum, Kael schlurft kauend den langen Gang. **217** Lehrer und Kael Nase an Nase, Kael kaut weiter.
- **218** Hand am Kristall. Nichts. Kurze, peinliche Schnitte: Lehrer schaut auf die Uhr, jemand hustet, Kael beißt ab, Kristall dreht sich gleichgültig.
- **219** Licht flackert, Kristall **für einen Herzschlag pechschwarz** (`k.pose(t, schwarz=1)`), alle anderen merken nichts (eingefroren). Rotes Fenster vor Kael: SYSTEMFEHLER / UNBEKANNTE EXISTENZ ERKANNT / MESSUNG NICHT MÖGLICH / ZUGRIFF VERWEIGERT, mindestens 2,4 s lesbar. Er hebt eine Braue.
- **220** Wieder normal, graues, fast mitleidiges Fenster RANG F / ABLEHNEN. Stille, Gesichter. **221** Explosion aus Gelächter. **222** Leon am Bühnenrand. **223** Kael betrachtet seine Hand, Hoffnung in den Augen: Hausaufgaben.

## 3 Der Schwächste der Schule · `k03.py` · `W.schulhof()`
Kael läuft entlang x = 0 Richtung Mensa (+Y). Die Begegnung findet bei Kael (0, 4, 0) Blick +Y, Leon (0, 9.5, 0) Blick −Y, Freunde bei x ±3.4 statt. Mira kommt von links (−9, 2).
- **301** Er schlendert, Hände in den Taschen, Blick auf das MENSA-Schild, alle drehen die Köpfe. **302/303** je eine tuschelnde Gruppe im Vordergrund, Kael unscharf dahinter.
- **304** Drei Paar Schuhe stellen sich in den Weg, Schwenk hoch. **305–307** Schuss/Gegenschuss, Kael schaut an Leon vorbei zur Mensa. Bei 307 entsteht der Feuerball in Leons Hand.
- **308** Wurf in Zeitlupe, wird riesig … weg. Kael blinzelt. **309** Leon schaut in die leere Hand. **310** Größerer Ball mit beiden Händen, Freunde gehen in Deckung, wieder weg. Kael schaut auf die Armbanduhr.
- **311** Uhr groß, dann er, sachlich. **312** Kragen gepackt, Nasen fast aneinander, Kael wird leicht angehoben, bleibt `genervt`.
- **313** Eis kriecht über das Pflaster, an Leons Schuhen hoch (Zapfen), Atem wird sichtbar. **314** Mira tritt ins Bild, Haare wehen, Frost um ihre Hand. **315–316** kurz, hart. **317** Blickduell, Leon reißt die Füße los, ein Schuh bleibt fast stecken, Abgang.
- **318** Mira tadelt, Kael schaut auf die Mensa-Uhr. **319** ehrlich. **320** Mira starrt, blinzelt. Hinter ihr schließt sich die Mensa-Tür. Kaels Schultern sinken.

## 4 Das Geheimnis · `k04.py` · `W.zimmer('abend')`
- **401** Tür auf, Rucksack fliegt in die Ecke, trifft eine Dose, Kael fällt in den Stuhl, der dreht sich halb. **402** müde, Finger schnippt. **403** Blaues Fenster (`paare(STATUS_FALSCH)`), sein Gesicht blau beleuchtet, Fahrt an den Werten vorbei, zuletzt MAGISCHE ENERGIE 0.
- **404** seufzt. **405** hebt den Finger, Kamera ganz ruhig. **406** Risse laufen, Fenster zerspringt, Licht geht aus (`lampen`), alles schwebt (`schweben`), der Sekundenzeiger bleibt stehen (`uhr`), draußen stehen die Stadtlichter.
- **407** Schwarzes Fenster, größer als er, `paare(STATUS_WAHR)`, zwei Einstellungen: halbnah über seine Schulter, dann nah auf RANG NULL und UNENDLICH. **408** WARNUNG! / DIE REALITÄT ERKENNT IHRE EXISTENZ NICHT AN, pulsiert, das Zimmer verzerrt sich leicht. **409** unbeeindruckt, trinkt aus einer schwebenden Dose.
- **410** Wischbewegung, alles fällt genau zurück, die letzte Dose kippelt. **411** Im Bett, Decke bis zum Kinn, gähnt. **412** Langsame Fahrt über die Bettkante nach unten in die Dunkelheit (`unterbett`), Staub, dann öffnet sich ein **riesiges rotes Auge**, das den ganzen Raum unter dem Bett füllt. **413** Auge nah, die Pupille stellt sich scharf, es lächelt fast.

## 5 Die Dungeon-Prüfung · `k05.py` · `W.portalplatz('morgen')`, `W.hoehle()`
- **501** Morgenlicht, Klasse vor dem Portal. **502–504** Lehrer wichtig. Bei „keinerlei Gefahr“ löst sich hinter ihm ein Buchstabe der Tafel oder das Portal zuckt kurz rot, nur Kael sieht es und gähnt.
- **505** Jeder Name ein Gesicht (Leon, Mira, Finn, Kael), genau auf dem Wort. **506–511** Dialog, Rucksack klatscht Kael in die Arme (508), er ist zufrieden.
- **512** Kapuze auf, vier Silhouetten gehen ins Blau. **513** Höhle, Staunen.
- **514** Actionmontage: kleine Monster springen an, Leons Flammen, Miras Eis, Zähler im Systemfenster 1/10 … 9/10. Ganz hinten Kael am Handy, ein Monster steht vor ihm, er geht einfach drumherum.
- **515** Leon posiert auf einem besiegten Monster. **516** Beben, Portal schrumpft weg, Kristalle kippen von blau nach rot (Welle von hinten nach vorn: `rot(x)`), Warnlicht. **517** rotes Fenster.
- **518** Riesige Ranganzeige, jeder Buchstabe schlägt ein: E, C, A, S, SS, Gesichter dazwischen. **519** FLUCHT NICHT MÖGLICH / ÜBERLEBENSWAHRSCHEINLICHKEIT: 0,00 PROZENT (rückwärts laufend). **520** Finn. **521** Leon weiß, Mira bereit. **522** Kael hält das Handy hoch, sucht Netz (`bild='kein_netz'`).

## 6–8 Thronsaal: feste Plätze (`W.thronsaal()`)
Kinder kommen durch das Tor bei y = −79. **Kael K = (0, −42, 0)** Blick +Y · **Mira (2.9, −46.4)** · **Finn (−4.2, −51)** kniend · **Leon ab 612 bewusstlos an der rechten Wand**, sitzend bei (29.5, −42), über ihm ein Krater mit Rissen · **Malzar** auf dem Thron bis 614, beim Schlag 615–704 bei **(2, −24.5)**, nach dem Sprung ab 704 bei **(0, −14)** Blick −Y, dort kniet er (715, 723 bis 815). Kael geht erst zu Beginn von 717 zu ihm auf **(0, −23.5)**, dort bleibt er bis 816.
Nach 711 stecken oder liegen die Schwerter verstreut (Anteil ruhig verkleinern), nach 719 schweben feine weiße Risse in der Luft.

### 6 Der vergessene König · `k06.py`
- **601** Aus der roten Höhle auf das Tor (`W.hoehle`, `tuer(x)`), violettes Licht fällt auf vier kleine Figuren. **602** Flug durch den Saal über das Schwertermeer zum Thron. **603** Fenster MALZAR – DER VERGESSENE KÖNIG / LEVEL 9.999 / RANG SS / PASSIVE FÄHIGKEIT: ABSOLUTE UNSTERBLICHKEIT, Augen glühen auf.
- **604** Stimme lässt Staub rieseln, Finn fällt auf die Knie. **605** Leon, Angst überspielt (Bein zittert). **606** Kleine Sonne wächst über ihm, der Saal wird golden. **607** Schrei. **608** Explosion, Druckwelle, weiß, Rauch. **609** Leon keucht, grinst. **610** Rauch zieht ab, der König sitzt unverändert, wischt sich ein Staubkorn vom Knie. **611** nah.
- **612** Ein Finger schnippt. Leon fliegt quer durch den Saal in die Wand. **613** Mira. **614** Riesige Eisspeere, er steht auf, sie zersplittern an der Luft vor ihm. **615** Er ist plötzlich da (Schnitt auf Lidschlag), Schwert hoch, Mira klein, Augen zu, es saust herab.
- **616** Schwarz/weiß-Blitz, der Schlag, Funken. Stille. Mira blinzelt. Enthüllung in drei Schnitten: Schuhe auf unversehrtem Boden, zwei Finger mit der Klinge, Kael (Muster: Probe 22: **linke** Hand, damit die Klinge neben dem Kopf vorbeigeht, nicht durch die Kapuze). **617** Mira. **618** über die Schulter, höflich, hält ihr den Rucksack hin.

### 7 Die wahre Kraft · `k07.py`
- **701** Er zieht, mit beiden Händen, stemmt den Fuß gegen den Boden, die Klinge rührt sich nicht. Kael schaut woanders hin. **702–703**. **704** Die zwei Finger drücken, Riss, tausend Teile (`ks.bruch`), er springt zurück, rutscht über den Boden. **705**. **706** Kapuze ab genau auf „Ein Schüler“.
- **707** Alle Schwerter heben sich (`heben`), die Decke ist voll Stahl, Finn und Mira klein darunter. **708** Arm fällt. **709** Flug (`flug`) von allen Seiten, Kael steckt die Hände in die Taschen. **710** Auf „lehne“ steht alles. **711** Kreisfahrt um ihn, eine Spitze Millimeter vor dem Auge (Muster: Probe 23), er schiebt sie mit einem Finger weg, danach fallen alle klirrend (`fallen`). **712** Finn.
- **713** Schwarze Energiekugel wächst (`dunkel=True`), Saal bebt, Steine lösen sich. **714** weg auf „Energie“. **715** Knie schlägt auf, Augen flackern. **716** Stolz und Verzweiflung. **717** Kael bleibt vor ihm stehen, Pause. **718** ganz ruhig, leise Kamerafahrt an sein Gesicht.
- **719** Glocke: Druckring, weiße `Risse` durch Raum, Boden und Luft, Krone zerspringt (`krone_bruch`), ein Splitter wird **schwarz**. **720** Fenster lila, Zeile durchgestrichen. **721** zitternde Knochenhände. **722** In Kaels Augen spiegelt sich etwas Uraltes (ganz kurz ein Kranz aus Licht hinter ihm). **723** Griff fällt, er kniet. **724–725** Ehrfurcht, Fahrt zurück. **726** `braue`, zum ersten Mal verwirrt.

## 8 Die verbotene Wahrheit · `k08.py`
- **801–802** Zwischen den Gesichtern kurze Visionen: ein Kind-großer Umriss vor einer entstehenden Welt, zwölf knieende Gestalten, Licht regnet auf Menschen. **803** trocken. **804** Mitleid. **805** Kaels Gesicht, `ernst`, erste harte Lichtkante.
- **806** Rote Ketten (`Kette` mit rotem Leuchten) schießen aus dem Nichts, Alarmlicht. **807** rotes Fenster LÖSCHUNG 0 → %. **808** er kämpft dagegen. **809** Hand hoch – und nichts hört auf. **810** lauter, beide Hände, `schock`. **811** Rotes Fenster ZUGRIFF VERWEIGERT / EIN HÖHERER ADMINISTRATOR IST AKTIV, sein Gesicht rot, 2,5 s lesbar. **812** Seine eigene Hand, sie zittert.
- **813** Ausgestreckte Hand löst sich auf (`wandel(m, 'staub')`), Kael greift danach, greift ins Leere. **814** nur noch Schädel und Augen. **815** letzte Partikel steigen, der schwarze Splitter (`splitter_krone`) fällt, springt zweimal, bleibt neben Miras Schuh liegen. **816** Kael allein im riesigen leeren Saal, Kamera weit oben.

## 9 Der zwölfte Thron · `k09.py` · `W.portalplatz('tag')`, dann `W.himmelsraum()`
- **901** Aus Weiß: die vier vor dem Portal, das hinter ihnen zusammenfällt. Retter mit Tragen. **902** Lehrer stürzt ins Bild. **903** Leon richtet sich auf, merkt beim Reden, wie gut das klingt. **904** Klasse rastet aus, hebt ihn hoch. **905** Finn reibt sich den Kopf, Mira betrachtet ihre Hände. **906** Kael abseits am Rand des Bildes, Arme locker, schaut zu.
- **907** Miras Hand in der Jackentasche, Splitter auf der Handfläche, violetter Blitz: eine Sekunde Erinnerung (Bild aus 616, entsättigt). **908** Sie dreht sich um, Blick über die jubelnde Menge zu ihm. Er schaut weg.
- **909** Senkrecht durch die Wolken nach oben, Licht, der Kreis der Throne. **910–914** Die Gestalten fast unbeweglich, nur Augen und Köpfe. gott1 = `goetter[0]` (weiß-gold, goldene Augen öffnen sich auf „erwacht“), gott2 = `goetter[1]`, gott3 = `goetter[5]`. Der leere Thron immer wieder im Hintergrund.
- **915** Lange Fahrt auf den zwölften Thron, Ketten, ein feiner Riss (`riss`), darunter glimmt die Inschrift auf: KAEL / DER GOTT DER REALITÄT / ADMINISTRATOR NULL, 2,5 s lesbar. **916** Kette bricht, Glieder fliegen auf die Kamera zu, Schwarz. **917** Nur ein kleines rotes Fenster im Schwarz: VERSIEGELUNG 1 / 12 AUFGEHOBEN. **918** Karte FORTSETZUNG FOLGT … (lässt sich mit `OHNE_KARTE = True` in `drehtext.py` weglassen, der Film endet dann sauber auf 917).
