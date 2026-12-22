# Hintergrundmusik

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
