# Blender in der Cloud (25.12.)

Blender läuft hier ohne Oberfläche als Python-Modul (`bpy` 5.3.1, kostenlos, Open Source). Es braucht keinen Zugang von Jonathan.

```bash
python3 -m venv ~/blender-venv && ~/blender-venv/bin/pip install -r block/blender/anforderungen.txt   # einmal pro Sitzung, ca. 10 s
~/blender-venv/bin/python block/blender/test_render.py        # Testbild mit Renderzeit
```

| Skript | Was |
|---|---|
| `test_render.py` | Machbarkeitstest: glatte Figur mit automatisch erzeugtem Skelett, echtes Licht, Cycles. Ergebnis `test_cycles.png` |
| `vrm_testfigur.py` | Testfigur in T-Pose mit VRM-Knochennamen → `block/modelle/testfigur.vrm` (prüft Blender → glTF → VRM → Engine) |
| `mixamo_testbewegung.py` | Schwerthieb im Mixamo-Format (`mixamorig:…`) → `block/bewegungen/test_hieb.fbx` |

**Was Blender hier kann:** Modelle aus Code bauen und umbauen, Skelett und Gewichte, Bewegungen erzeugen und als FBX oder glTF ausgeben, Dateien umwandeln (FBX ↔ glTF/VRM), mit Cycles fotorealistisch rendern.

**Grenzen:**
- Keine Grafikkarte, deshalb kein EEVEE. Cycles auf der CPU braucht ~29 s pro 1080p-Bild schon für eine einfache Szene, eine Kampfszene geschätzt 1–3 min pro Bild.
- Freies Modellieren wie mit der Maus (Gesichter, Haare) ist nicht möglich. Dafür fertige Figuren nehmen (VRoid, siehe `block/3D-FIGUREN.md`).

**Gelernt beim Test:**
- FBX-Export für Bewegungen immer mit `bake_anim_simplify_factor=0.0`, sonst stimmen die Zwischenbilder nicht.
- Beim Export auf ein Bild mit Ruhehaltung (T-Pose) stellen, dann steht die T-Pose als Grundstellung in der Datei, wie bei Mixamo.
