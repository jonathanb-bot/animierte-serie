# bsp-anime – Anime-Endkampf mit echten 3D-Figuren, ohne Stimme (Jonathan 24.12.)

Auftrag: „nur mit 3D-Figuren, ohne Stimmen, eine Anime-Kampfszene, ultrarealistisch – wie der Endkampf von Solo Leveling, 1:1 nachbauen, damit ich schauen kann, ob du das gut kannst“.
Einen 1:1-Nachbau einer fremden Anime-Szene (Figuren, Designs, Choreografie) bauen wir nicht. Stattdessen ein **eigener Endkampf im gleichen Stil**:
silberhaariger Schwertkämpfer gegen einen riesigen Lava-Dämon auf einem Ruinenplatz unter rotem Mond.

- **Echte 3D-Figuren** (`kampf.js`): Gelenk-Gerüst (Hüfte, Bauch, Brust, Hals, Kopf, Arme, Beine), Haltungen als Winkel (`haltung`, `mische`), wehender Mantel, Schwert mit leuchtender Schneide (ziehen/wegstecken), Anime-Augen mit leuchtender Iris. Dämon in Menschengröße gebaut und × 8,3 skaliert (~33 Einheiten hoch), Lava-Risse, Hörner (eine Spitze bricht ab), Großschwert (bricht).
- **Wirkung**: Bloom auf allem Glühenden, echte Schatten, Spiegelung auf Metall (`umgebung`), Bodennebel und Glut, Klingen-Schweif, Schockwellen-Ringe, Trümmer, Funken, Staub, Flammen, Aura mit glühenden Bodenrissen, Speedlines (Zeichenfläche über dem Bild), Zeitlupe und Kreisfahrten, weiche Blitze.
- **Ablauf** (`szene.js`, 19 Einstellungen, 37,6 s): Ankunft → Dämon erwacht → Augen → Schwert ziehen → Riesenschlag und Ausweichen → den Arm hinauf → Sprung, Drehung, Horn ab → Gebrüll → Rückhand gegen die Säule → am Boden → Aura → Ansturm → Zusammenprall in der Luft → durch Klinge und Dämon → Landung, Schwert zurück → der Dämon zerbirst in Glut → Abgang.
- **Ton** (`tonspur.py`): keine Stimme; `geschichte.wav` mit Spannungsbogen (Stille am Boden und beim Wegstecken), Geräusche auf jeder Aktion, weicher Begrenzer nur auf Musik/Geräusch, −15 LUFS.
- `plan.py` schreibt `plan_final.json` (Abschnitte ohne Wörter → keine Untertitel).
- Rendern: Workflow „Querformat 3D rendern“, folge=bsp-anime, format=quer, stueck=6.
- Belichtung 1,32 (`toneMappingExposure` in `szene.js`): beim ersten Render war das erste Bild zu dunkel für die Prüfung im Workflow (9,5, nötig ≥ 12), jetzt 17,9. Blitze nur 2–3 Bilder lang, sonst liegt ein grauer Schleier über dem Bild.
- Grenze: Die Figuren sind aus Grundkörpern gebaut (kein Modellier-Programm, keine Motion-Capture-Animation). „Ultrarealistisch“ wie ein Kinofilm ist damit nicht erreichbar; Ziel ist ein stimmiger, dynamischer Anime-Kampf in 3D.
