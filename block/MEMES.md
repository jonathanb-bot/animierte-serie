# Aktuelle Memes einbauen (Auftrag Jonathan 23.12.)

Vorbild war https://vm.tiktok.com/ZGdVNvbr1/ („In meiner Stadt gibt es 3 memes“, 15.12., 1,1 Mio. Aufrufe, 79.100 Likes, 15.900 Mal geteilt, 99 s).
Wir übernehmen das Prinzip, nicht Handlung, Figuren oder Lied.

## Was das Vorbild gut macht
- Die Memes sind **Bewohner der Stadt** mit eigenem Ort und eigenem Ausruf, keine eingeblendeten Clips.
- Jedes Meme steckt erst eine Person an, dann Bäcker, Busfahrer, Oma, Bürgermeister. Das Wort kommt jedes Mal in einem neuen, unpassenden Moment.
- In den ersten 5 s sieht man alle drei. Etwa alle 1,4 s ein neues Bild. Das Ausruf-Wort springt groß ins Bild.
- Neben der Aufzählung läuft ein Rätsel („Wer ist Nummer vier?“). Die Wendung trifft den Erzähler: Er selbst wird das Meme.

## So bleibt es aktuell
1. **Jede Woche (Lauf Wochenanalyse, Sa) und vor jeder Meme-Folge neu suchen:** WebSearch, Modus „extended“: „aktuelle TikTok Memes Deutschland <Monat Jahr>“, „Know Your Meme trending <Monat Jahr>“, dazu 1 Suche pro Meme. Wenn vidIQ-Credits da sind: `vidiq_instagram_tiktok_outlier_search` (5 Credits, letzte 14 Tage, deutsch). Know Your Meme lässt sich nicht direkt abrufen (403), die Suche zeigt es trotzdem.
2. In `memes.json` eintragen: seit wann, zuletzt gesehen, Bedeutung, Geste/Wort bei uns, Quelle, `halt` (Tage, meist 28). `stand` auf heute setzen. Unklares als unklar eintragen.
3. **`python3 block/memes.py JJJJ-MM-TT`** mit dem Tag, an dem die Folge ERSCHEINT: `frisch` = benutzen, `kühlt ab` = nur kleiner Hintergrund-Gag, `vorbei` = weglassen.
4. Danach `python3 block/memes.py --benutzt "Name" bNN`. Dasselbe Meme höchstens alle 3 Folgen.

## Wie viel?
- **Normale Folge: höchstens 1 Meme als kurzer Hintergrund-Gag** (1–3 s), ohne Erklärung. Die Folge muss auch für Leute funktionieren, die das Meme nicht kennen. Nie über einen wichtigen Hinweis der Handlung legen.
- **Meme-Folge: höchstens 1 pro Woche**, an einem Tag „In meiner Stadt …“ oder „Was wäre, wenn …“. Das Meme ist der Motor der Regel, der Bauplan gilt voll (`folge-32/zeilen.py` ist das Muster).
- **Geschichts-Folgen: keine Memes.** Lange Videos: 1–2 Gags, eher zeitlose, weil sie erst nach Wochen richtig laufen.
- Vorproduzierte Folgen: Meme-Gags erst kurz vor dem Rendern prüfen und notfalls die eine Zeile löschen.

## Verboten
- Echte Personen aus Memes zeigen, nennen oder nachbauen, besonders Kinder. Nur Geste und Wort, gespielt von unseren Figuren.
- Fremde Tonaufnahmen, Lieder oder Liedtexte. Ausrufe spricht unsere Stimme oder sie stehen nur im Bild.
- Fremde Meme-Figuren 1:1 nachbauen (auch nicht die Kartoffel aus dem Vorbild). Memes, die Gruppen verspotten, sexuell oder gewalttätig sind: nie, auch wenn sie viele Aufrufe haben.

## Baukasten `memes.js` (Test: `FOLGE=memes-test node mitten.cjs 0.9,4.6,8.75`)
`const M = await import("../memes.js");`, in `grund:` nach `S.grund(t)` immer `M.aus()`.
- `M.trainiert(t, figur, ort, drehung, { wort: "HUSS!", t0 })`: Alle feiern, einer prellt stur den Ball (Meme „Huss Huss Huss“).
- `M.hoertNicht(t, rufer, hase, ort, { wort: "HUGO!", t0, ab })`: Kind mit `haelt: "kohlblatt"` ruft, `STARS.hugo` hört nicht. Ab `ab` geht er weg.
- `M.singen(t, fritz, [leute], ort, { wort: "LA LA LA!" })`: `STARS.fritz` singt, alle machen mit.
- Eigenes Titelbild für kurze Folgen (wenn Jonathan keins schickt): Vorlage `titel-32/szene.js`, Text mit `titelbild.py`.
- `M.ruf(nummer, wort, ort, alter 0…1, größe)`: jedes beliebige Ausruf-Wort als Comic-Text. Damit geht jedes neue Meme ohne neuen Bau.
