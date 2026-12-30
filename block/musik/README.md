# Hintergrundmusik

**„In this town – Spedup“ (Xoetsy)** – seit 30.12.2026 der eine Song hinter **allen** Videos, leise (Jonathan 30.12.: „das als Hintergrundmusik,
aber leise, und das auch generell für alles, was gepostet wird“, Issue #70). Blockstadt DE + EN, Querformat, Baugeschichten, jede Art.

- MP3 von Jonathan, 63,4 s, 92 BPM, rein instrumental (Spracherkennung findet keinen Gesang), gleichmäßig laut.
- **Verschlüsselt abgelegt** (`in_this_town.enc` + `song.json`), weil das Repo öffentlich ist und der Song nicht uns gehört. `song.py` öffnet ihn
  in Jonathans Umgebung von selbst (einer der Schlüssel `GEMINI_API_KEY_2` … `_7` genügt). Die offene WAV liegt nur in `privat/` (`.gitignore`).
  Anderer Song: `python3 block/musik/song.py --neu <mp3> "<Titel>" "<Künstler>"`.
- **Schleife:** genau 5 × 10,435 s = 52,17 s, Naht mit 98 % Ähnlichkeit; 8 Minuten am Stück geprüft: keine Löcher, kein Sprung über 3,1 dB.
- **Pegel:** 18 LU unter der Stimme (vorher 12), Geräusche wie bisher. Gemessen an Baugeschichte 1: Spracherkennung versteht mit Song 98 % der Wörter
  wie ohne. Der Song liegt fast ganz im Stimmbereich (99 % zwischen 300 und 3500 Hz), deshalb nicht lauter machen.
- **Rechte:** fremder Song. Auf YouTube kann eine Urheberrechts-Meldung kommen → prüfen und Jonathan sagen. Notlösung: `MUSIK=lustig`.

Die Stücke darunter (lizenzfrei) werden seitdem nur noch mit `MUSIK=lustig|geschichte|ernst` benutzt.

**`hintergrund.wav`** – seit 15.12.2026 der feste Hintergrundsound für **alle** Videos (Blockstadt, Querformat 3D, Probe-Videos, DE + EN,
auch Horror – Jonathan 15.12.: „Hintergrundmusik ändern … ähnlich, aber clean … Horror komplett entfernen, nur das, was du für besser hältst“).

- Herkunft: eigens erzeugt mit vidIQ (Lyria), **original und lizenzfrei** (royalty-free), Instrumental. musicId `0b51b7fb-8906-43f2-854d-ab6909bc0a30`.
- Prompt: „Exciting adventurous storytime background music for animated short videos: plucked strings, ukulele and marimba over a soft punchy
  beat, curious and slightly suspenseful but fun mood, driving rhythm at 99 BPM, clean modern mix with warm bass, steady energy from start to end,
  seamless loop feel“.
- Ausgewählt aus zwei Kandidaten (A: Marimba/Pizzicato, B: dieses). B gewählt, weil es sofort mit voller Energie startet (A blendet leise ein),
  die Schleifennaht besser passt (Ähnlichkeit 0,47 statt 0,19) und nur 29 % seiner Energie im Stimmbereich 300–3500 Hz liegt (A: 58 %) →
  die Stimme bleibt klarer. 100 BPM wie der alte Sound, aber ohne Löcher/Sprecher-Reste (Pegelsprünge > 4 dB: 19 statt 55).
- Bearbeitung: nur die Ausblendung am Ende abgeschnitten (86,8 s). `tonbib.bett_vorbereiten` sucht den Schleifenpunkt; Pegelausgleich ist für
  dieses saubere Stück aus (`BETT_SAUBER = True`).
- Der alte Sound (aus Jonathans Vorbild-TikTok, Sprecher herausgetrennt) wird nicht mehr benutzt.

**`geschichte.wav`** – seit 16.12.2026 die Musik für **Geschichts-Folgen** (Jonathan 16.12.: „für solche geschichtlichen Themen die Musik ein bisschen
dramatischer, ein bisschen spannender … eine perfekte heraussuchen“). Gilt für Blockstadt und Querformat 3D, DE + EN.

- Wird automatisch genommen, wenn die Folge in `zeilen.py` `THEMA = "geschichte"` setzt (oder `MUSIK=geschichte`), siehe `tonbib.bett_thema`.
  Alle anderen Folgen behalten `hintergrund.wav`. Stimme bleibt unbearbeitet (#41), Abstand Stimme–Musik wie immer 12 LU.
- Herkunft: vidIQ (Lyria), **original und lizenzfrei**, Instrumental. musicId `486f4528-338d-4a69-835a-9cf09040f912`.
- Prompt: „Dramatic, suspenseful cinematic documentary underscore for history storytime short videos: driving low string ostinato, deep
  taiko-style drums and soft punchy toms, dark pulsing synth bass, a simple haunting piano motif on top, tense but adventurous and gripping
  mood, steady driving rhythm at 100 BPM, constant energy from the first second to the end, clean modern mix …, leaving space in the midrange
  for a narrator, seamless loop feel“.
- Ausgewählt aus zwei Kandidaten (A: dieses, B: „epic tense trailer“ mit Staccato-Celli und Kriegstrommeln). A gewählt, weil es ohne Loch
  durchläuft und sich zur Mitte hin steigert (−17 → −14 dB); B hat bei 57–75 s einen Einbruch auf −24 dB (Loch mitten in der Folge).
  A hat nur 20 % seiner Energie im Stimmbereich 300–3500 Hz (B 33 %, hintergrund.wav 29 %) → Stimme bleibt am klarsten.
  Test an b17 „Der Tunnel“: Spracherkennung unverändert, alle Zeilen erkannt.
- Bearbeitung: nur Stille und einzelner Schlussschlag am Ende abgeschnitten (81,3 s); Schleife über `bett_vorbereiten`.

**`ernst.wav`** – seit 22.12.2026 für **ernste Videos** (`ART = "ernst"`), Jonathan 22.12.: „die Musik sowie Erzähler sollen jedes Mal zur Art des Videos anders gewählt werden“.
- Herkunft: vidIQ (Lyria), original und lizenzfrei, Instrumental, 25 Credits (von Jonathan freigegeben). musicId `53204c7d-a970-43a9-93cf-0b9f5c935d58`.
- Prompt: „Dark, serious cinematic documentary underscore about a global catastrophe: deep sustained low strings and sub bass drone, slow heavy distant drum hits, a ticking pulse like a clock, sparse lonely piano notes, tense rising brass swells in the middle, then a quiet hopeful string melody near the end. Steady 80 BPM …“
- Bearbeitung: Ende abgeschnitten (98,5 s), leiser Anfang langsam angehoben (nur Musik). 22 % der Energie im Stimmbereich.
- Noch kein eigenes Stück: `herz` (nimmt hintergrund.wav), `weltall` (nimmt ernst.wav). Neue Stücke kosten je 25 Credits, vorher fragen.
