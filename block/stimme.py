"""Erzählstimme für Blockstadt-Folgen (gemeinsam für alle Folgen, ersetzt die Kopien von stimme4.py/zusammen*.py).

Jonathan 23.11. abends: „Die Stimme ist zu leise im Vergleich zum Hintergrund und hat noch nicht dieses Etwas,
damit es spannend ist – mehr freudige Stimme wie im Vorbild.“ Gemessen am Vorbild (Monster-im-Dunkeln-Video):
  Vorbild: Stimme 12 dB über dem Hintergrund, Pausen Ø 0,47 s, Melodie-Spanne ~20 Halbtöne, F0 ~204 Hz
  Folge 1: Stimme  3 dB über dem Hintergrund, Pausen Ø 0,81 s, Melodie-Spanne ~16 Halbtöne, F0 ~200 Hz
Darum: fröhliche Storytime-Anweisung (Hörproben 23.11., höchste Melodie), Auswahl nach Melodie, kurze Pausen.
Die Lautstärke regelt tonbib.Ton.mischen (Abstand 12 LU).
Seit 24.11. abends (Jonathan): Die Stimme bleibt unverändert – keine Tonhöhen-Anpassung, kein Kompressor/EQ, kein Tempo.

    import sys; sys.path.insert(0, "..")
    from stimme import erzeugen, zusammen
    erzeugen(zeilen, ".")                                  # → stimme.wav + plan.json (Gemini „Puck“)
    zusammen(".", extra={5: 0.3, 19: 0.4})                 # → stimme_final.wav + plan_final.json
    zusammen(".", extra={...}, yt=True, ohne=[{3}, {3, 9}])  # → stimme_yt.wav + plan_yt.json (≤ 88,9 s)
"""
from __future__ import annotations
import json, os, subprocess, sys, tempfile
from pathlib import Path
import numpy as np

WURZEL = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(WURZEL))

ANWEISUNG = ("ein fröhliches Kind, das ein Storytime-Video für TikTok erzählt: hell, energiegeladen und verspielt, "
             "hörbar lächelnd, zügig und ohne lange Pausen, stark betonte Schlüsselwörter, Spannung mit hoher Stimme "
             "aufbauen und bei Pointen kurz innehalten")
if os.environ.get("SPRACHE") == "en":   # englische Fassung (Jonathan 24.11.: zweiter englischer Post, sobald es mehr Gemini-Schlüssel gibt)
    # 29.11.: englisch lag Puck meist bei 140–180 Hz statt der Akku-Tonlage 206 Hz → ausdrücklich hohe, helle Kinderstimme verlangen
    ANWEISUNG = ("a cheerful ten-year-old kid telling a TikTok storytime video: high, bright childlike voice, energetic and playful, audibly smiling, brisk with no long pauses, "
                 "strongly stressed key words, build suspense with a higher voice and pause briefly before punchlines")
# NEUE ERZÄHLERSTIMME FÜR DIE 2D-FIGUREN (Jonathan 20.12.: „bitte eine passende Stimme heraussuchen und anwenden“, Issue #59/#60):
# „ich“ ist jetzt der coole Junge mit Kopfhörern → Gemini „Zubenelgenubi“ (Google: „casual“). Hörprobe 20.12. gegen Puck, Fenrir, Sadachbia,
# Achird, Umbriel, Laomedeia: lässigster Klang, schnell (≈ 175 Wörter/min), lebendige Melodie (16–25 HT), DE + EN fehlerfrei erkannt,
# Tonlage stabil 123–140 Hz. Gilt für alle neuen Folgen (Blockstadt DE + EN, Querformat). Alte Folgen neu sprechen nur mit ERZAEHLER=puck.
# Auswahl wie bei Puck nur durch neue Anfragen (nie pitchen, #41): Zielfenster COOL_HZ ± COOL_HT.
COOL = ("ein cooler, selbstbewusster, witziger Junge von etwa vierzehn Jahren, der seine eigene verrückte Geschichte für ein YouTube-Animationsvideo erzählt: "
        "lässig und locker, verschmitzt, mit trockenem Humor und echter Spannung, lebendig und schnell, wie ein beliebter Storytime-YouTuber, natürlich und nicht vorgelesen")
COOL_EN = ("a cool, confident, funny boy around fourteen telling his own crazy story for a YouTube animation: laid-back and relaxed, cheeky, "
           "dry humor with real suspense, lively and fast, like a popular storytime YouTuber, natural, not reading aloud")
COOL_STIMME, COOL_HZ, COOL_HT, COOL_SPANNE = "Zubenelgenubi", 130.0, 1.5, 14.0
def puck():   # alte Kinderstimme nur noch auf ausdrücklichen Wunsch (alte Folgen nachsprechen)
    return os.environ.get("ERZAEHLER", "").lower() == "puck"
# GESCHICHTS-FOLGEN (Jonathan 16.12.: „für die geschichtlichen Sachen einen neutralen Erzähler“): statt der Kinderstimme Puck ein ruhiger,
# neutraler Doku-Erzähler – Gemini „Orus“ (Hörprobe 16.12. gegen Charon und Sadaltager: gleich gut verständlich, ruhigste Melodie 9,7 HT,
# und Jonathans bewährte Erzählerstimme). Automatisch, wenn zeilen.py THEMA = "geschichte" setzt (oder ERZAEHLER=geschichte).
# Keine Auswahl nach der Akku-Tonlage (die gilt nur für Puck), ein Versuch pro Abschnitt. Papa spricht dann Charon (sonst gleiche Stimme wie der Erzähler).
NEUTRAL = ("ein ruhiger, neutraler Dokumentar-Erzähler: klare, warme, sachliche Stimme, deutlich und gut verständlich, gleichmäßiges Tempo, "
           "spannend durch Betonung statt durch Übertreibung, wie in einer hochwertigen Geschichts-Doku")
NEUTRAL_EN = ("a calm, neutral documentary narrator: clear, warm, factual voice, very easy to understand, steady pace, "
              "suspenseful through emphasis rather than exaggeration, like a high-quality history documentary")
# ERZÄHLER NACH ART DES VIDEOS (Jonathan 22.12.: „die Musik sowie Erzähler sollen jedes Mal zur Art des Videos anders gewählt werden“).
# In zeilen.py ART = "lustig" (Standard, Zubenelgenubi) | "geschichte" (Orus) | "ernst" | "herz" | "weltall". Hörproben 22.12. gemessen (F0, Melodie, Tempo):
# ernst: Charon 105 Hz, 21 HT, 155 W/min (Algenib 92 Hz/143, Alnilam 106 Hz, aber flach 9 HT) · weltall: Sadaltager 139 Hz, 28 HT · herz: Achird 112 Hz, 9 HT, weich.
PROFILE = {
    "ernst": ("Charon", "ein ernster, ruhiger Erzähler einer großen Kino-Dokumentation über eine Katastrophe: tiefe, volle Stimme, langsam steigende Spannung, zügig ohne lange Pausen, nie reißerisch, am Ende hoffnungsvoll",
              "a serious, calm narrator of a big cinematic documentary about a catastrophe: deep, full voice, slowly rising tension, brisk without long pauses, never sensational, hopeful at the end"),
    "herz": ("Achird", "ein warmherziger Erzähler, der eine Geschichte über Familie erzählt: weich, nah, lächelnd, natürlich und nicht vorgelesen",
             "a warm-hearted narrator telling a story about family: soft, close, smiling, natural and not reading aloud"),
    "weltall": ("Sadaltager", "ein begeisterter, kluger Wissenschafts-Erzähler: staunend, klar, neugierig, mit Freude am Entdecken, natürlich",
                "an enthusiastic, clever science narrator: full of wonder, clear, curious, enjoying discovery, natural"),
}
def art():
    a = os.environ.get("ERZAEHLER") or ""
    if not a:
        try:
            import importlib.util; spz = importlib.util.spec_from_file_location("_zeilen_art", os.path.join(os.getcwd(), "zeilen.py"))
            m = importlib.util.module_from_spec(spz); spz.loader.exec_module(m); a = getattr(m, "ART", None) or getattr(m, "THEMA", None) or ""
        except Exception: a = ""
    return a.lower()
def geschichte():
    t = os.environ.get("ERZAEHLER")
    if not t:
        try:
            import importlib.util; spz = importlib.util.spec_from_file_location("_zeilen_thema", os.path.join(os.getcwd(), "zeilen.py"))
            m = importlib.util.module_from_spec(spz); spz.loader.exec_module(m); t = getattr(m, "ART", None) or getattr(m, "THEMA", None)
        except Exception: t = None
    return (t or "").lower() == "geschichte"
# Jonathans Regel bleibt: nie flüstern oder hauchen. „Gleichbleibende Lautstärke“ fällt hier weg, weil sie den Vortrag
# flach machte; die Lautstärke gleicht danach der Kompressor an.
VOLL = ", immer mit voller, klarer Sprechstimme, niemals flüstern oder hauchen"
VOLL_EN = ", always in a full, clear speaking voice, never whisper or breathe the words, in natural American English"
# PERFEKTE TONLAGE (Jonathan 29.11.): „In meiner Stadt hat jeder einen Akku über dem Kopf“ (folge-05) ist die perfekte Stimme,
# genau diese Tonlage überall (DE + EN, Blockstadt und Querformat). Gemessen: Median 206 Hz, alle Abschnitte 198–213 Hz,
# Melodie-Spanne 18–22 HT. Weil die Stimme nie bearbeitet wird (Issue #41), wird nur AUSGEWÄHLT: jeder Abschnitt wird so oft
# neu angefragt, bis er im Fenster ZIEL_HZ ± FENSTER_HT liegt (höchstens VERSUCHE Mal, sonst der nächstliegende Versuch).
ZIEL_HZ = 206.0
FENSTER_HT = 0.75   # ±0,75 Halbtöne ≈ 197–215 Hz
MIN_SPANNE = 17.0
PAUSE = 0.12        # zwischen zwei Zeilen (vorher 0,2 + 0,2)
EXTRA_MAX = 0.45    # längste Spannungspause zusätzlich (Vorbild: Ø 0,47 s)


def _f0s(y, sr):
    x = y[::3]; sr = sr // 3; fs = []
    for i in range(0, len(x) - 1024, 320):
        q = x[i:i + 1024]
        if np.sqrt((q ** 2).mean()) < 0.02: continue
        c = np.correlate(q, q, 'full')[1023:]; lo, hi = sr // 600, sr // 80; k = lo + np.argmax(c[lo:hi])
        if c[k] > 0.5 * c[0]: fs.append(sr / k)
    return np.array(fs) if fs else np.array([ZIEL_HZ])


def _ruhe_kuerzen(y, sr, max_s=0.1):
    """Stille am Anfang und Ende einer Zeile auf max_s kürzen."""
    e = np.convolve(np.abs(y), np.ones(240) / 240, "same"); laut = np.where(e > 0.01)[0]
    if not len(laut): return y, 0.0
    a = max(0, laut[0] - int(max_s * sr)); b = min(len(y), laut[-1] + int(max_s * sr))
    return y[a:b], a / sr


# Figurenstimmen (Jonathan 29.11.): „verschiedene Stimmen für Opa, Mama und einem selber“. Du selbst = Erzähler (seit 20.12. Zubenelgenubi, früher Puck).
# Im Text eine Zeile mit „opa: …“, „mama: …“ oder „papa: …“ beginnen (nur die wörtliche Rede, ohne „sagt Opa“) –
# diese Zeile spricht dann die Figurenstimme, ebenfalls unbearbeitet (Issue #41). Stimmen nach den Hörproben vom 7.11.
FIGUREN = {
    "opa": ("Gacrux", "ein Opa um die 70: tiefe, warme, etwas raue Stimme, gemütlich und natürlich, wie ein echter Opa im Alltag, nicht vorgelesen",
            "a grandpa around seventy: deep, warm, slightly rough voice, cozy and natural, like a real grandpa in everyday life, not reading aloud"),
    "mama": ("Kore", "eine Mutter um die 40: warme, natürliche Frauenstimme, lebendig, wie eine echte Mama im Alltag, nicht vorgelesen",
             "a mother around forty: warm, natural female voice, lively, like a real mom in everyday life, not reading aloud"),
    "papa": ("Orus", "ein Vater um die 40: tiefe, warme, volle Männerstimme, natürlich wie ein echter Papa im Alltag, nicht vorgelesen",
             "a father around forty: deep, warm, full male voice, natural like a real dad in everyday life, not reading aloud"),
    # q05 (18.12.): Gegenspieler Herr Grau, reicher alter Vermieter – kühl und knapp, aber natürlich (keine Effekte, #41)
    "grau": ("Algenib", "ein reicher, strenger alter Mann um die 70: tiefe, kühle, knappe Stimme, ruhig und bestimmt, natürlich, nicht vorgelesen, nicht übertrieben böse",
             "a rich, stern old man around seventy: deep, cool, clipped voice, calm and firm, natural, not reading aloud, not cartoonishly evil"),
    # q06 (20.12.): Gegenspielerin Frau Krall, reiche „Schlafkönigin“ – kühl, gelangweilt-vornehm, natürlich (keine Effekte, #41)
    "krall": ("Pulcherrima", "eine reiche, elegante Frau um die 55: kühle, selbstsichere, etwas gelangweilt-vornehme Stimme, ruhig, natürlich, nicht vorgelesen, nicht übertrieben böse",
              "a rich, elegant woman around fifty-five: cool, self-assured, slightly bored and posh voice, calm, natural, not reading aloud, not cartoonishly evil"),
    # Stars (23.12., bibliothek-2d/stars.js) – Vorschlag, noch NICHT gehört: vor der ersten Folge die Zeile anhören, sonst andere Stimme wählen
    "blitz": ("Sulafat", "eine freche, flotte Oma um die 75: warme, helle Stimme, schnell und verschmitzt, natürlich, nicht vorgelesen",
              "a cheeky, quick grandma around seventy-five: warm, bright voice, fast and mischievous, natural, not reading aloud"),
    # q07 (24.12.): Herr Stempel vom Amt für alles (STARS.stempel) – pingeliger Beamter, knapp und förmlich, natürlich (keine Effekte, #41)
    "stempel": ("Rasalgethi", "ein pingeliger Beamter um die 55 vom Amt: förmliche, knappe, etwas näselnde Stimme, sehr korrekt und von sich überzeugt, natürlich, nicht vorgelesen, nicht übertrieben böse",
                "a fussy official around fifty-five: formal, clipped, slightly nasal voice, very correct and self-assured, natural, not reading aloud, not cartoonishly evil"),
    # q08 (31.12.): Baron Bling (STARS.bling, Gegner) und Kiosk-Kalle (STARS.kalle) – noch nicht gehört, Zeilen nach dem Erzeugen anhören (#41: nur Auswahl)
    "bling": ("Fenrir", "ein protziger, reicher Angeber um die 45: laute, selbstverliebte, gut gelaunte Männerstimme, großspurig und schnell, natürlich, nicht vorgelesen, nicht übertrieben böse",
              "a flashy rich show-off around forty-five: loud, self-loving, cheerful male voice, boastful and quick, natural, not reading aloud, not cartoonishly evil"),
    "kalle": ("Umbriel", "ein gemütlicher Kioskbesitzer um die 50: entspannte, freundliche, etwas schlitzohrige Männerstimme, wie ein echter Verkäufer, natürlich, nicht vorgelesen",
              "a laid-back kiosk owner around fifty: relaxed, friendly, slightly sly male voice, like a real shopkeeper, natural, not reading aloud"),
    "toni": ("Leda", "ein kleiner, fröhlicher Toaster wie ein aufgewecktes Kind: helle, quirlige Stimme, begeistert, natürlich, nicht vorgelesen",
             "a small cheerful toaster like a lively kid: bright, bubbly voice, excited, natural, not reading aloud"),
}


def sprecher(zeile):
    """'opa: Hallo' → ('opa', 'Hallo'); sonst (None, zeile)."""
    import re
    m = re.match(r"^\s*(%s)\s*:\s*(.*)$" % "|".join(FIGUREN), zeile, re.S | re.I)
    return (m.group(1).lower(), m.group(2)) if m else (None, zeile)


def erzeugen(zeilen, ordner=".", gruppe=3, versuche=None, normieren=True):
    from ton import gemini as G, audio as A
    G.stimm_kette = lambda y: y
    G._rauschtor = lambda y, **k: y.astype(np.float32)
    G.MAX_PAUSE = 0.35
    # 28.11.: Englisch bekam bisher die deutsche Hülle („Sprich den folgenden deutschen Text …“) → Gemini sprach Zeilen teils deutsch.
    EN = os.environ.get("SPRACHE") == "en"
    PROF = PROFILE.get(art()); GESCH = geschichte() or bool(PROF); PUCK = puck()   # GESCH = fester Erzähler ohne Auswahl nach Tonhöhe
    ERZ = "Orus" if GESCH else ("Puck" if PUCK else COOL_STIMME)
    anw = (NEUTRAL_EN if EN else NEUTRAL) if GESCH else (ANWEISUNG if PUCK else (COOL_EN if EN else COOL))
    Z_HZ, F_HT, M_SP = (ZIEL_HZ, FENSTER_HT, MIN_SPANNE) if PUCK else (COOL_HZ, COOL_HT, COOL_SPANNE)
    if PROF: ERZ, anw = PROF[0], PROF[2] if EN else PROF[1]; print(f"  Art „{art()}“: Erzähler {ERZ}", flush=True)
    if not GESCH: print(f"  Erzähler {ERZ} (Ziel {Z_HZ:.0f} Hz ± {F_HT} HT)", flush=True)
    if GESCH and not PROF: print("  Geschichts-Folge: neutraler Erzähler Orus (Jonathan 16.12.)", flush=True)
    if EN: G.figur_setzen(anw, "en"); G.STIL = G.STIL.replace(G.NORMAL_EN, VOLL_EN); MARKE = "Speak only the text"
    else: G.figur_setzen(anw); G.STIL = G.STIL.replace(G.NORMAL, VOLL); MARKE = "Nur den Text sprechen"
    basis = G.STIL; versuche = versuche or int(os.environ.get("VERSUCHE", "3"))
    if GESCH: versuche = 2   # neutraler Erzähler: keine Tonhöhen-Auswahl, zweiter Versuch nur, wenn der erste (fast) stumm war   # Jonathan 01.12.: höchstens 3 Versuche (Kontingent), bester wird genommen
    ordner = Path(ordner); roh = zeilen; sp = [sprecher(z) for z in roh]; zeilen = [t for _, t in sp]
    # Abschnitte: höchstens `gruppe` Zeilen, ein neuer Abschnitt bei jedem Sprecherwechsel
    GR = [0]
    for i in range(1, len(zeilen)):
        if sp[i][0] != sp[i - 1][0] or i - GR[-1] >= gruppe: GR.append(i)
    GR.append(len(zeilen))
    out, anp, info = [], [], []
    for gi in range(len(GR) - 1):
        teil = zeilen[GR[gi]:GR[gi + 1]]; kand = []; wer = sp[GR[gi]][0]
        if wer:   # Figurenstimme: eigene Anweisung, keine Auswahl nach Tonhöhe
            name, de, en = FIGUREN[wer]; name = "Charon" if (GESCH and wer == "papa" and ERZ != "Charon") else name; G.figur_setzen(en if EN else de, "en" if EN else "de")
            o = G.sprechen(teil, [0] * len(teil), stimme=name, anfragen=1)
            print(f"  Abschnitt {gi + 1}: {wer} ({name})", flush=True)
            info.append((wer, name)); out += o; anp += [1.0] * len(teil); G.STIL = basis; continue
        for v in range(versuche):
            G.STIL = basis.replace(MARKE, " " * (v + 11) + MARKE)
            try: o = G.sprechen(teil, [0] * len(teil), stimme=ERZ, anfragen=1)
            except G.KontingentErschoepft:
                if kand: break
                raise
            y = np.concatenate([g.audio for g in o]); fs = _f0s(y, A.SR); f0 = float(np.median(fs))
            st = 12 * np.log2(fs / f0); spanne = float(np.percentile(st, 95) - np.percentile(st, 5))
            ab = abs(12 * np.log2(f0 / Z_HZ)); wert = ab + (0 if ab <= F_HT else 3) - 0.1 * min(spanne - M_SP, 4)
            if len(fs) < 20: wert = 99.0   # 15.12.: (fast) stummer Versuch (Gemini las die Stilanweisung, Rest abgeschnitten) – nie auswählen, die Ersatz-Tonhöhe 206 Hz täuscht sonst einen Treffer vor
            print(f"  Abschnitt {gi + 1} Versuch {v + 1}: F0 {f0:.0f} Hz, Spanne {spanne:.1f} HT, Wert {wert:.2f}", flush=True)
            kand.append((wert, f0, spanne, o))
            if (ab <= F_HT and spanne >= M_SP) or (GESCH and wert < 99): break
        wert, f0, spanne, o = min(kand, key=lambda k: k[0]); info.append((round(f0), round(spanne, 1)))
        if not GESCH and abs(12 * np.log2(f0 / Z_HZ)) > F_HT:
            print(f"  ACHTUNG Abschnitt {gi + 1}: {f0:.0f} Hz liegt außerhalb der Tonlage {Z_HZ:.0f} Hz ± {F_HT} HT – neu erzeugen (VERSUCHE erhöhen)", flush=True)
        out += o; anp += [Z_HZ / f0] * len(teil)

    def angleich(y, r):
        return y   # Jonathan 24.11. abends: Stimme auf natürlicher Höhe lassen, keine Tonhöhen-Änderung mehr
        r = float(np.clip(r, 2 ** (-2 / 12), 2 ** (2 / 12)))
        if abs(12 * np.log2(r)) < 0.4: return y
        with tempfile.TemporaryDirectory() as d:
            A.schreiben_wav(d + '/a.wav', y)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', d + '/a.wav', '-af',
                            f'rubberband=pitch={r:.4f}:formant=preserved:pitchq=quality', d + '/b.wav'], check=True)
            return A.laden(d + '/b.wav')
    t = 0.0; teile = []; plan = []
    for z, g, r in zip(zeilen, out, anp):
        y, ab = _ruhe_kuerzen(angleich(g.audio, r), A.SR)
        plan.append({"text": z, **({"sprecher": sp[len(plan)][0]} if sp[len(plan)][0] else {}), "start": t, "dauer": len(y) / A.SR, "woerter": [[t + a - ab, t + b - ab, w] for a, b, w, *_ in g.woerter]})
        teile += [y, np.zeros(int(PAUSE * A.SR), dtype=np.float32)]; t += len(y) / A.SR + PAUSE
    x = np.concatenate(teile).astype(np.float32)
    # Jonathan 24.11. abends: Stimme NICHT verändern – kein Kompressor, kein EQ, kein Hochpass, keine Tonhöhe.
    # Nur gleichmäßig verstärkt (Spitze −1 dBFS), damit sie nicht zu leise im Mix landet.
    if normieren: x = x * (10 ** (-1 / 20) / max(1e-6, float(np.abs(x).max())))   # normieren=False: Teilstücke, die danach gemeinsam verstärkt werden
    with tempfile.TemporaryDirectory() as d:
        A.schreiben_wav(d + "/v.wav", x)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", d + "/v.wav", "-ar", "48000", str(ordner / "stimme.wav")], check=True)
    json.dump({"dauer": len(x) / A.SR, "zeilen": plan, "abschnitte": info}, open(ordner / "plan.json", "w"), ensure_ascii=False, indent=1)
    print("Dauer", round(len(x) / A.SR, 1), "Abschnitte (F0, Spanne):", info)


def zusammen(ordner=".", extra=None, yt=False, ohne=None, ziel=88.9, tempo=None, start0=0.25):
    """Zeilen mit Pausen aneinanderlegen. extra: {Zeile: zusätzliche Pause in s} (wird auf EXTRA_MAX begrenzt).
    yt=True: schneller (tempo, Standard 1,05) und ggf. Zeilen weglassen (ohne = Liste von Mengen, erste passende gilt)."""
    import soundfile as sf
    ordner = Path(ordner); extra = {k: min(EXTRA_MAX, v) for k, v in (extra or {}).items()}
    quelle = ordner / "stimme.wav"; p = json.load(open(ordner / "plan.json"))
    if yt:
        tempo = 1.0   # Issue #41 (Jonathan 24.11.): Stimme nie bearbeiten – kein Tempo, keine Tonhöhe; für YouTube lieber Zeilen weglassen
        x, sr = sf.read(str(quelle), dtype="float32")
        for z in p["zeilen"]:
            z["start"] /= tempo; z["dauer"] /= tempo; z["woerter"] = [[w[0] / tempo, w[1] / tempo, w[2]] for w in z["woerter"]]
    else:
        x, sr = sf.read(quelle, dtype="float32")
    x = x.mean(1) if x.ndim > 1 else x
    weg, fak = set(), 1.0
    if yt:
        for kand in (ohne or [set()]):
            sprache = sum(z["dauer"] for i, z in enumerate(p["zeilen"]) if i not in kand); n = len(p["zeilen"]) - len(kand)
            rest = sum(v for k, v in extra.items() if k not in kand) or 1
            fak = (ziel - start0 - 1.6 - sprache - n * PAUSE) / rest; weg = set(kand)
            if fak >= 0.3: break
        fak = min(1.0, max(0.0, fak))
    teile = [np.zeros(int(start0 * sr), np.float32)]; t = start0; neu = []
    for i, z in enumerate(p["zeilen"]):
        if i in weg:
            vorher = neu[-1]["start"] + neu[-1]["dauer"]; neu.append({"text": z["text"], "start": vorher - 0.25, "dauer": 0.0, "woerter": []}); continue
        a = int(z["start"] * sr); b = int((z["start"] + z["dauer"]) * sr); y = x[a:b]; off = t - z["start"]
        neu.append({"text": z["text"], "start": t, "dauer": len(y) / sr, "woerter": [[w[0] + off, w[1] + off, w[2]] for w in z["woerter"]]})
        pause = PAUSE + fak * extra.get(i, 0); teile += [y, np.zeros(int(pause * sr), np.float32)]; t += len(y) / sr + pause
    y = np.concatenate(teile); name = "yt" if yt else "final"
    sf.write(ordner / f"stimme_{name}.wav", y, sr)
    json.dump({"dauer": len(y) / sr, "zeilen": neu}, open(ordner / f"plan_{name}.json", "w"), ensure_ascii=False, indent=1)
    print(f"{name}: Stimme {len(y) / sr:.2f} s, Video {neu[-1]['start'] + neu[-1]['dauer'] + 1.6:.2f} s"
          + (f", ohne Zeilen {sorted(weg)}, Pausenfaktor {fak:.2f}" if yt else ""))
    return neu
