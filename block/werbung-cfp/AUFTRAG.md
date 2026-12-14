# Probe-Video „Crash for Parts“ (Roblox) – Auftrag von Jonathan (14.12. abends), Start 15.12. um 08:00

Jonathan: „Erstelle ein animiertes Kurzvideo als Probe für eine Serie zum Roblox-Spiel ‚Crash for Parts‘ … auch auf Englisch … alles morgen um 8 machen.“

**Format:** Hochformat 9:16 (1080×1920, 30 fps, #50), 45–60 s, Roblox-Look mit kantigen, bunten Blockfiguren (unsere Blockstadt-Engine `block/`),
sonniger Comic-Stil, schnelle Schnitte, mitreißende Musik. Hauptfigur in jeder Szene derselbe Junge mit roter Kappe und blauem Shirt. Er erzählt
aus dem Off in der Ich-Form, locker und ein bisschen angeberisch (Puck, Akku-Tonlage, unbearbeitet #41). Sprache Deutsch, dazu eine englische Fassung.
**Kein Text im Bild außer am Schluss** (also auch keine Ein-Wort-Untertitel; Rangliste und Weitenanzeige gehören zur Szene und sind erlaubt).

| Szene | Zeit | Bild | Erzähler |
|---|---|---|---|
| 1 | 0–8 s | Luftaufnahme über eine kleine, sonnige Blockstadt mit Garagen und Werkstätten. Am Stadtrand eine riesige Startrampe, davor eine Schlange bunter Autos. | „In meiner Stadt gibt es nur eine Sache, die alle machen …“ |
| 2 | 8–18 s | Schnelle Montage: Ein Smart, ein Chevrolet Impala und ein Dodge Charger rasen nacheinander die Rampe hoch, fliegen durch die Luft und krachen in den Boden. Türen, Räder und Motorhauben fliegen ab, Funken und Goldmünzen spritzen. Eine Figur hebt ein glänzendes Turbo-Teil aus den Trümmern. | „Jeder versucht, sein Auto über die Rampe zu schießen und komplett zu zerstören. Je weiter du fliegst, desto mehr Geld bekommst du. Damit baust du dein Auto aus und fliegst noch weiter.“ |
| 3 | 18–26 s | Der Junge schraubt in einer engen Garage an einem kleinen, verbeulten Auto. An der Wand hängt eine Rangliste, sein Name steht ganz unten. Andere Figuren lachen freundlich. | „Ich war … sagen wir mal, nicht der Beste.“ |
| 4 | 26–36 s | Ein großes Garagentor öffnet sich langsam, Nebel, Gegenlicht. Darin steht ein weißer Koenigsegg Jesko Absolut. Die anderen lassen staunend ihre Werkzeuge fallen, der Junge grinst. | „Aber ich hatte einen Vorteil, den die anderen nicht hatten. Ich konnte mir einen Jesko Absolut kaufen.“ |
| 5 | 36–48 s | Der Jesko schießt die Rampe hoch und fliegt in Zeitlupe über die Stadt, über Berge und an kleinen Raumschiffen vorbei. Er landet mit einem riesigen Crash. Eine Weitenanzeige zählt hoch, die Rangliste springt, sein Name steht auf Platz 1, Konfetti. | „Und plötzlich war ich der beste Spieler der Welt.“ |
| 6 | 48–56 s | Der Junge steht lässig vor dem rauchenden Wrack, dreht sich zur Kamera und zeigt nach unten. Einblendung: „Crash for Parts – jetzt auf Roblox · Link im Profil“ | „Und wenn du auch in meine Welt willst: Spiel jetzt Crash for Parts auf Roblox. Link in meinem Profil.“ |

Englisch: Text in `zeilen_en.json`, Einblendung „Crash for Parts – now on Roblox · Link in bio“, Rangliste/Weitenanzeige auf Englisch (m → ft nicht nötig, „m“ ist ok).

**Bisher vorbereitet (14.12.):** `zeilen.py` (DE, wörtlich nach Vorgabe), `zeilen_en.json`, `stimme.py` (alle Zeilen in einer Gemini-Anfrage).
Die Zeilen werden später per eigenem Zeitplan auf die Szenenzeiten gelegt (Stimme nur verschoben, nie bearbeitet), z. B. Zeile 0 bei 0,3 s,
1–3 ab 8,3 s, 4 bei 18,6 s, 5–6 ab 27 s, 7 bei ~44 s (Name springt auf Platz 1), 8–9 ab 48,5 s → Gesamt ~57 s.

**Bau-Plan (neue Teile in die Bibliothek `block/objekte.js` + `KATALOG.md`):**
- `O.crashauto({typ: "smart"|"impala"|"charger"|"jesko"|"klein", farbe, verbeult})` aus Blöcken (Roblox-Look), Teile einzeln (`userData.teile`:
  Türen, Räder, Motorhaube, Rest), dazu `O.crashSetzen(auto, t, t0, {kraft, boden})` – deterministische Flugbahnen, flackerfrei.
- `O.schanze({laenge, hoehe, breite})` (riesige Startrampe), `O.garage({breite, tor})` mit Rolltor (`userData.tor` 0…1), Goldmünzen, Turbo-Teil (glänzend),
  `O.berg({hoehe})`, kleines Raumschiff, Nebel + Gegenlicht im Garagentor, Weitenanzeige, Rangliste (`leinwand`), Konfetti (`Rq.konfetti…`), Rauch (`Al.rauch`).
- Eigene Kulisse „Crash-Stadt“ an einem freien Ort (z. B. Welt (3200, 0, 3200)), Tag + Wolken (`uTag`, `uWolken`).
- Untertitel für dieses Video aus: Option `untertitel: false` in `B.start` (`block/folge.js`) ergänzen, alte Folgen unverändert.
- Schluss-Einblendung als eigenes HTML-Overlay in der Szene, mit Roblox-Logo (Marken erlaubt, #42; ggf. `LOGO.roblox` in `logos.js` bauen).
- Musik: fester Hintergrundsound (`tonbib`), Crash-Geräusche (boom, klick/glocke für Münzen, jubel bei Platz 1).
- Standbilder prüfen (Realismus #46: nichts steckt ineinander), rendern DE + EN, kodieren mit `kodieren.sh`, Endkontrolle (#47).

**Liefern:** beide MP4 Jonathan im Chat schicken (Probe). Posten nur, wenn Jonathan es sagt – höchstens 2 Videos pro Tag und Plattform
(am 15.12. läuft schon die Blockstadt-Folge).
