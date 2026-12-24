# Packaging: Titel und Thumbnail – Analyse des TikToks von „adavia“ (24.12.2026)

Quelle: TikTok `https://vm.tiktok.com/ZGdV2bqaw/` („#youtubeautomation“, 2:58, Bildschirmaufnahme mit Kamera-Einblendung, Überschrift
„the most COMMON mistake stopping channels from $10K+ a month“). Auftrag Jonathan: „anschauen und alle Informationen einbauen – auch die 3D-Figuren“.
Ausgewertet: 25 Standbilder und das ganze Gesprochene (eigene Spracherkennung, englisch).

## 1. Worum es geht

Ein YouTube-Automation-Coach zerlegt einen zwei Wochen alten Kanal mit KI-Tiervideos (3D-gerenderte Tiere auf Inseln). Seine These:
**„Die Videos zu machen ist der leichte Teil. Packaging ist der schwere Teil.“** Packaging = Titel + Thumbnail zusammen.

## 2. Das Beispiel

| Video | Aufrufe | Thumbnail |
|---|---|---|
| „What Happens When 2 Tigers Evolve on Separate Islands for 5 Million Years — Then Meet?“ | **824.000** | zwei große Tiger, die sich anfauchen: links orange im Sumpf-Dschungel, rechts weiß im Schnee, in der Mitte ein glühender Lava-Riss; oben „SEPARATED FOR / 5,000,000 YEARS“, unten „THEN THEY MEET“ |
| gleiche Idee mit Bären | 95.000 | links ein winziger Schwarzbär auf einer Dschungelinsel, rechts ein großer Eisbär, viel leeres Meer, Riss nicht in der Mitte, Eis auch auf der Dschungelseite |
| gleiche Idee mit Elefanten | 19.000 | ein Elefant winzig |
| „Katze und Maus“ | ~1.000 | Idee verlassen („losing the plot“) |
| frühere Videos (Pandas, Papageien, Taube, Nilpferd) | 1.000–23.000 | ein Tier auf einer kleinen Insel, viel leeres Blau; Pandas „sehen aus wie Animation von 1995“ |

## 3. Alle Regeln aus dem Video

1. **Packaging ist das Wichtigste.** Erst Titel und Thumbnail planen, dann das Video. Nie ein Video ohne starkes Packaging veröffentlichen.
2. **Zuerst das erfolgreichste Video eines Kanals ansehen** (eigener oder fremder Kanal): Was hat funktioniert? Die Idee behalten, das Packaging verbessern.
3. **Regel Nr. 1: Titel und Thumbnail passen zusammen.** Man muss am Thumbnail erraten können, worum es im Video geht.
4. **Zwei Hauptfiguren („subjects“), die sich gegenüberstehen** (Tiger 1 / Tiger 2). Die Hauptfiguren sind das Wichtigste im Bild.
5. **Split-Format:** in der Mitte geteilt, zwei Gegenpole (Schnee ↔ Sumpf-Dschungel, kalt ↔ warm). „Extrem verbreitet auf YouTube“, funktioniert, weil der Kontrast sofort zu sehen ist.
6. **Hauptfiguren riesig.** Kein leerer Platz, der nichts zur Geschichte beiträgt (das „extra Meer“). Lieber näher heran, damit die Figuren größer werden.
7. **Übertreiben.** Die Leute schauen auf dem Handy und auf dem Fernseher, niemand geht nah an den Bildschirm. Jede Figur größer und deutlicher als „realistisch“.
8. **Beide Seiten gleich stark.** Nicht eine Figur groß und die andere winzig (der winzige Bär „kann man kaum sehen“).
9. **Sauber in der Mitte teilen, jede Seite rein.** Kein Eis auf der Dschungelseite, die Trennlinie genau mittig: „Kleinigkeiten zählen, YouTube ist Psychologie.“
10. **Bei der Idee bleiben.** Was funktioniert hat, sauber weiterführen; ein Sprung zu einem schwächeren Thema („Katze und Maus“) verliert die Zuschauer.
11. **Bildqualität:** veraltet aussehende 3D-Figuren („wie 1995“) wirken billig und werden nicht geklickt.

## 4. Die 3D-Figuren im Gewinner-Thumbnail

- Moderne, detailreiche 3D-Figuren wie aus einem aktuellen Animationsfilm: weiches Fell/Material, Glanzlichter, kräftige Farben, klare Silhouette.
- Ganzkörper, groß (füllen 70–90 % der Bildhöhe ihrer Hälfte), einander zugewandt, übertriebener Ausdruck (Fauchen, offene Mäuler) – die Spannung entsteht zwischen den beiden.
- Jede Figur steht in „ihrer“ Welt (eigene Farbe, eigenes Licht); in der Mitte ein leuchtender Riss als Grenze.
- Text: oben die Ausgangslage klein + groß („SEPARATED FOR“ / „5,000,000 YEARS“), unten der Haken („THEN THEY MEET“), gelb mit dickem dunklem Rand,
  ergänzt den Titel statt ihn zu wiederholen (Titel = Frage, Thumbnail = Lage + Spannung).

## 5. Vergleich mit unseren Thumbnails (q07–q14, ChatGPT)

- Schon gut: Split-Format mit schräger Trennlinie, Gegenpole warm/kalt, wenige große Wörter, roter Pfeil, übertriebene Gesichter.
- Verstößt gegen Regel 6/8 (Hauptfigur zu klein): **q10 rechts** (Oma winzig im Fenster eines kleinen Hauses), **q11 rechts** (Opa winzig oben im Turm),
  **q14 rechts** (ich winzig auf dem Mathebuch), **q08 links** (Opa winzig auf der Hand). Bei Ideen, deren Witz „winzig“ ist, trotzdem so nah heran, dass die kleine Figur groß und klar zu sehen ist (Hand oder Buch füllt das Bild).
- Unsere Figuren sind flach gezeichnet. Laut Auftrag „auch die 3D-Figuren“ sollen sie im Thumbnail künftig als hochwertige 3D-Figuren erscheinen – **dieselben Figuren** (gleiche Gesichter, Frisuren, Kleidung, Farben), nur modern gerendert, damit Thumbnail und Video zusammenpassen (Regel 3).

## 6. Umgesetzt

- `quer/thumbnails/PROMPT-chatgpt.md`: Packaging-Regeln und 3D-Figuren im Prompt, zu kleine Hauptfiguren in den Bildideen vergrößert.
- `taeglich/laeufe/quer.md` Schritt 10b: Packaging-Prüfliste vor jedem Thumbnail, eigenes Thumbnail im Split-Format.
- `block/thumbnail.py --split`: zwei Rohbilder → zwei Hälften mit schräger Trennlinie, Hauptfigur jeweils groß herangezoomt, Text oben je Hälfte.
- `CLAUDE.md` + Issue (dringlich).
