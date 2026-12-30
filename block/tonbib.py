"""Ton-Bibliothek für die Blockstadt-Folgen: Musik nach Stimmung + Geräusche + Mischung.

Jonathan 23.11.: „Musik soll auf die Stimmung angepasst sein.“ Jede Zeile des Drehbuchs bekommt eine Stimmung.
Aufeinanderfolgende Zeilen mit gleicher Stimmung bilden einen Abschnitt, jeder Abschnitt seine eigene Musik
(Akkordfolge, Instrumente, Tempo), mit weichen Übergängen. Wie im Vorbild: gehaltene, warme Flächen, kein Schlagzeug.

    from tonbib import Ton
    T = Ton("plan_final.json")                      # Zeitplan der Folge
    T.musik(["staunen"] * 4 + ["spannung"] * 6 + …)  # eine Stimmung pro Zeile
    T.fx(T.wz("knall", 5), T.boom(), 0.6)             # Geräusche an Wortzeiten
    T.mischen("stimme_final.wav", "mix.wav")

Stimmungen: staunen, geheimnis, spannung, grusel, action, aufbau, triumph, froh, traurig, stille
"""
from __future__ import annotations
import json
import os
import numpy as np
import soundfile as sf

SR = 48000
BETT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "musik", "hintergrund.wav")   # fester Hintergrundsound (25.11.; seit 15.12. sauberes, lizenzfreies Stück, siehe musik/README.md)
BETT_SAUBER = True   # 15.12.: neues Stück ohne herausgetrennten Sprecher → kein Löcher-Füllen (Pegelausgleich) mehr, nur Schleifenpunkt
# Jonathan 16.12.: Geschichts-Folgen bekommen ein eigenes, dramatischeres und spannenderes Stück (musik/geschichte.wav, siehe musik/README.md).
# Gewählt wird es automatisch, wenn die Folge in zeilen.py THEMA = "geschichte" setzt (oder MUSIK=geschichte in der Umgebung); sonst hintergrund.wav.
# Jonathan 22.12.: „Musik und Erzähler jedes Mal passend zur Art des Videos wählen“ → ART in zeilen.py ("lustig" | "geschichte" | "ernst" | "herz" | "weltall").
# herz und weltall haben noch kein eigenes Stück (ab Januar, 25 vidIQ-Credits je Stück, vorher fragen) und nehmen solange das genannte Ersatzstück.
BETTEN = {k: os.path.join(os.path.dirname(BETT), v) for k, v in {"geschichte": "geschichte.wav", "ernst": "ernst.wav", "herz": "hintergrund.wav", "weltall": "ernst.wav", "lustig": "hintergrund.wav"}.items()}
# Jonathan 30.12.: „Das als Hintergrundmusik, aber leise, und das auch generell für alles, was gepostet wird“ → EIN Song hinter jedem Video,
# egal welche ART: „In this town – Spedup“ (Xoetsy), verschlüsselt abgelegt, siehe musik/song.py und musik/README.md.
# ART/THEMA wählen seitdem nur noch den Erzähler (stimme.py). Die alten Stücke gibt es nur noch über MUSIK=lustig|geschichte|ernst (Notlösung).
SONG_LEISER = 10 ** (-6 / 20)   # „aber leise“: Musik 6 dB leiser als bisher (Stimme rund 18 LU über der Musik statt 12), Geräusche bleiben gleich laut
SONG_ANGLEICH = 10 ** (-0.8 / 20)   # (gemessen) Song so laut wie hintergrund.wav machen, damit der Abstand Musik–Geräusche in alten und neuen Folgen stimmt
def song_datei():
    import importlib.util; sp = importlib.util.spec_from_file_location("_song", os.path.join(os.path.dirname(BETT), "song.py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.song_datei()
def bett_thema():
    t = os.environ.get("MUSIK")
    if not t: return song_datei()
    p = BETTEN.get(t.lower())
    return p if p and os.path.exists(p) else BETT
f = lambda m: 440 * 2 ** ((m - 69) / 12)

AKKORDE = {"Am": [57, 60, 64], "F": [53, 57, 60], "C": [48, 55, 60, 64], "G": [55, 59, 62], "Dm": [50, 57, 62, 65], "E": [52, 56, 59],
           "Em": [52, 55, 59], "Fmaj7": [53, 57, 60, 64], "Bb": [46, 53, 58, 62], "Asus": [57, 62, 64], "Cmaj7": [48, 55, 59, 64],
           "Am7": [57, 60, 64, 67], "Dsus": [50, 55, 57, 62], "Bbmaj7": [46, 53, 57, 62], "Gsus": [55, 60, 62]}
# Stimmung → (Akkordfolge, Sekunden je Akkord, Lautstärke Fläche, Glocken-Melodie?, Pulse (Abstand s, Ton) oder None, Tremolo, Helligkeit)
STIMMUNGEN = {
    "staunen":   (["Am", "F", "C", "G"], 4.2, 0.32, True, None, 0.0, 5),
    "geheimnis": (["Am7", "Fmaj7", "Dsus", "Em"], 4.6, 0.28, True, None, 0.15, 4),
    "spannung":  (["Am", "F", "Dm", "E"], 3.6, 0.26, False, (0.66, 33), 0.4, 5),
    "grusel":    (["Am", "Bb", "Am", "E"], 4.0, 0.22, False, (1.15, 31), 0.3, 3),
    "action":    (["Dm", "Bb", "C", "Am"], 2.4, 0.28, False, (0.40, 38), 0.5, 6),
    "aufbau":    (["F", "G", "Asus", "E"], 2.6, 0.28, False, (0.30, 45), 0.5, 6),
    "triumph":   (["F", "C", "G", "Fmaj7"], 3.2, 0.40, True, None, 0.0, 7),
    "froh":      (["C", "G", "Am", "F"], 2.8, 0.30, False, None, 0.0, 5),
    "traurig":   (["Am", "F", "C", "G"], 5.0, 0.24, False, None, 0.0, 3),
    "stille":    ([], 0, 0, False, None, 0, 0),
}


def env(d, a=0.01, r=0.1):
    k = int(d * SR); e = np.ones(k); ka = min(k, max(1, int(a * SR))); kr = min(k, max(1, int(r * SR)))
    e[:ka] = np.linspace(0, 1, ka); e[-kr:] *= np.linspace(1, 0, kr); return e


def bett_vorbereiten(x, sr=SR, sauber=None):
    """Hintergrundsound für die Schleife vorbereiten (Jonathan 29.11., „Musik mehr wie das Original“), nur die Musik:
    Pegel geglättet (0,8 s, höchstens +9/−6 dB) gegen die Löcher vom Heraustrennen des Sprechers, Schleifenpunkt dort,
    wo das Ende dem Anfang am ähnlichsten ist. Gibt (stereo, Länge eines Durchlaufs, Überblendung) zurück.
    Wird auch von ton/mix.py benutzt."""
    x = np.stack([x, x], 1) if x.ndim == 1 else x[:, :2]; SR_ = sr
    if BETT_SAUBER if sauber is None else sauber:   # 15.12.: sauberes Stück – Dynamik bleibt, nur der beste Schleifenpunkt wird gesucht
        mid = x.mean(1); ueb = int(1.5 * SR_); kopf = mid[:ueb]; such = mid[-int(12 * SR_):]
        from scipy.signal import fftconvolve
        kor = fftconvolve(such, kopf[::-1], "valid"); en = np.sqrt(fftconvolve(such ** 2, np.ones(ueb), "valid")) + 1e-9
        schnitt = len(mid) - len(such) + int(np.argmax(kor / en)) + ueb; return x[:schnitt], schnitt, ueb
    # 14.12. (Jonathan: „Musik flüssiger“): Fenster 0,8 → 0,5 s – füllt die Löcher vom herausgetrennten Sprecher enger,
    # Pegelsprünge je 0,5 s 2,7 → 1,7 dB, je 1 s 1,1 → 0,9 dB (gemessen an musik/hintergrund.wav); die einzelnen Töne bleiben.
    mid = x.mean(1); k = int(0.5 * SR_); c = np.concatenate([[0.0], np.cumsum(mid ** 2)]); a = np.arange(len(mid)) - k // 2
    env = np.sqrt((c[np.clip(a + k, 0, len(mid))] - c[np.clip(a, 0, len(mid))]) / k) + 1e-9
    ziel = np.median(env[env > env.max() * 0.02]); g = np.clip(ziel / env, 10 ** (-6 / 20), 10 ** (9 / 20))
    k2 = int(0.3 * SR_); c2 = np.concatenate([[0.0], np.cumsum(g)]); a2 = np.arange(len(g)) - k2 // 2
    g = (c2[np.clip(a2 + k2, 0, len(g))] - c2[np.clip(a2, 0, len(g))]) / k2; x = x * g[:, None]
    ueb = int(1.5 * SR_); kopf = mid[:ueb] * g[:ueb]; such = mid[-int(12 * SR_):] * g[-int(12 * SR_):]
    from scipy.signal import fftconvolve
    kor = fftconvolve(such, kopf[::-1], "valid"); en = np.sqrt(fftconvolve(such ** 2, np.ones(ueb), "valid")) + 1e-9
    schnitt = len(mid) - len(such) + int(np.argmax(kor / en)) + ueb   # Länge eines Durchlaufs (Ende der Überblendung)
    return x[:schnitt], schnitt, ueb


class Ton:
    def __init__(self, planpfad=None, dauer=None):
        planpfad = planpfad or os.environ.get("PLAN", "plan_final.json")
        self.p = json.load(open(planpfad))
        self.Z = [z["start"] for z in self.p["zeilen"]]; self.E = [z["start"] + z["dauer"] for z in self.p["zeilen"]]
        self.DAUER = dauer or (self.E[-1] + 1.6); self.n = int(self.DAUER * SR)
        self.m = np.zeros(self.n); self.f = np.zeros(self.n); self.js = np.zeros(self.n); self.rng = np.random.default_rng(5)

    # ---------- Zeiten ----------
    def leer(self, i): return not self.p["zeilen"][i]["woerter"]
    def wz(self, wort, zeile, ende=False):
        zl = self.p["zeilen"][zeile]
        if not zl["woerter"]: return zl["start"]
        w = next(w for w in zl["woerter"] if w[2].strip(".,!?:„“\"").lower() == wort.lower()); return w[1] if ende else w[0]

    # ---------- Bausteine ----------
    def add(self, buf, t0, y, g=1.0):
        a = int(t0 * SR)
        if a < 0: y = y[-a:]; a = 0
        b = min(self.n, a + len(y))
        if b > a: buf[a:b] += y[:b - a] * g
    def flaeche(self, ms, d, hell=6, a=1.2, r=1.6, trem=0.0):
        t = np.arange(int(d * SR)) / SR; y = np.zeros_like(t)
        for m in ms:
            for det in (-0.08, 0.0, 0.07):
                fr = f(m) * 2 ** (det / 12)
                for h in range(1, hell + 1): y += np.sin(2 * np.pi * fr * h * t + h * 1.3 + det * 40) / h ** 1.6
        y /= max(1, len(ms)) * 3 * 1.7
        if trem: y *= 1 - trem * 0.5 * (1 + np.sin(2 * np.pi * 7.5 * t))
        return y * env(d, a, r)
    def glocke(self, m, d=2.5):
        t = np.arange(int(d * SR)) / SR; fr = f(m)
        return (np.sin(2*np.pi*fr*t) + 0.4*np.sin(2*np.pi*fr*2.76*t)*np.exp(-t*3) + 0.2*np.sin(2*np.pi*fr*5.4*t)*np.exp(-t*6)) * np.exp(-t * 1.6) * env(d, 0.003, 0.2)
    def klavier(self, m, d=2.0):
        t = np.arange(int(d * SR)) / SR; fr = f(m)
        return sum(np.sin(2*np.pi*fr*h*t) * np.exp(-t*(1.5 + h)) / h for h in range(1, 6)) * env(d, 0.004, 0.3)
    def puls(self, m, d=0.35):
        t = np.arange(int(d * SR)) / SR; fr = f(m)
        return (np.sin(2*np.pi*fr*t) + 0.3*np.sin(4*np.pi*fr*t)) * np.exp(-t * 9) * env(d, 0.005, 0.05)
    @staticmethod
    def hall(y, mix=0.3):
        out = y.copy()
        for d, g in [(0.089, 0.6), (0.137, 0.5), (0.211, 0.42), (0.297, 0.34), (0.401, 0.26), (0.533, 0.18), (0.71, 0.12)]:
            k = int(d * SR); z = np.zeros_like(y); z[k:] = y[:-k] * g; out += z * mix
        return out

    # ---------- fester Hintergrundsound (Jonathan 25.11.) ----------
    def bett(self, pfad=None):
        """Seit 30.12.: der feste Song (song_datei), leise. Davor: Jonathan 25.11.: hinter jedes normale Video genau dieser Hintergrundsound,
        Datei musik/hintergrund.wav (Musik aus dem Vorbild-TikTok, Sprecher herausgetrennt), läuft in Schleife mit
        weichem Übergang über die ganze Folge. Die Stimme wird nicht verändert (Issue #41); gepegelt wird nur das Bett in mischen()."""
        pfad = pfad or bett_thema(); print("   Hintergrundmusik:", os.path.basename(pfad)); x, sr = sf.read(pfad, dtype="float64"); x = np.stack([x, x], 1) if x.ndim == 1 else x[:, :2]
        assert sr == SR, "Hintergrundmusik muss 48 kHz haben"
        # Jonathan 29.11.: „Musik muss mehr ans Original kommen“. Drei Annäherungen (nur die Musik, nie die Stimme):
        # 1) Stereo bleibt erhalten (bisher Mono-Mischung, das Original ist stereo).
        # 2) Pegel geglättet: Durch das Heraustrennen des Sprechers schwankte das Bett sekündlich zwischen −41 und −16 dB
        #    (Löcher, wo der Sprecher war). Ein langsamer Pegelausgleich (0,8 s, höchstens +9/−6 dB) macht es so gleichmäßig
        #    wie ein durchlaufendes Musikbett im Original.
        # 3) Schleife an der Stelle geschnitten, die dem Anfang am ähnlichsten ist (kein hörbarer Sprung im Takt).
        x, schnitt, ueb = bett_vorbereiten(x)
        if os.path.basename(pfad) == "in_this_town.wav": x = x * SONG_ANGLEICH; self.leise = SONG_LEISER   # Jonathan 30.12.: „aber leise“
        out = np.zeros((self.n, 2)); pos = 0; ein = np.linspace(0, 1, ueb)[:, None]; aus = 1 - ein
        while pos < self.n:
            y = x.copy()
            if pos: y[:ueb] *= ein
            y[-ueb:] *= aus; e = min(self.n, pos + len(y)); out[pos:e] += y[:e - pos]; pos += len(y) - ueb
        rest = int(1.2 * SR); out[-rest:] *= np.linspace(1, 0, rest)[:, None]   # am Ende ausblenden
        self.bett_st = out if not hasattr(self, "bett_st") else self.bett_st + out
        self.m += out.mean(1); self.abschnitte = [("bett", 0.0, self.DAUER)]; return self.abschnitte

    # ---------- Musik nach Stimmung ----------
    def musik(self, stimmungen, start=0.0, hall=0.35):
        """stimmungen: eine Stimmung pro Zeile (Liste) → Abschnitte mit eigener Musik.
        Seit 25.11.: Bei normalen Folgen ersetzt der feste Hintergrundsound (bett) die erzeugte Musik, sobald
        musik/hintergrund.wav existiert. Horror (Stimmung „grusel“) oder EIGENE_MUSIK=1 behalten die erzeugte Musik."""
        if os.path.exists(BETT): return self.bett()   # 15.12. (Jonathan): immer der feste Hintergrundsound, auch bei Horror – keine Ausnahme mehr
        assert len(stimmungen) == len(self.Z), f"{len(stimmungen)} Stimmungen für {len(self.Z)} Zeilen"
        abschnitte = []; i = 0
        while i < len(stimmungen):
            j = i
            while j + 1 < len(stimmungen) and stimmungen[j + 1] == stimmungen[i]: j += 1
            a = start if i == 0 else self.Z[i] - 0.4; b = self.Z[j + 1] - 0.4 if j + 1 < len(stimmungen) else self.DAUER
            abschnitte.append((stimmungen[i], a, b)); i = j + 1
        roh = np.zeros(self.n)
        for st, a, b in abschnitte:
            folge, dauer, laut, glocken, puls, trem, hell = STIMMUNGEN[st]
            if not folge: continue
            t = a; k = 0
            while t < b:
                ch = AKKORDE[folge[k % len(folge)]]; d = min(dauer, b - t) + 1.0
                self.add(roh, t, self.flaeche([m + 12 for m in ch] + [ch[0]], d, hell=hell, a=0.6 if k else 0.9, r=1.0, trem=trem), laut)
                if glocken:
                    for s in range(2):
                        self.add(roh, t + 0.4 + s * dauer / 2, self.glocke(ch[(k + s) % len(ch)] + 24, 2.2), 0.09)
                t += dauer; k += 1
            if puls:
                abst, ton = puls; t = a
                while t < b - 0.2: self.add(roh, t, self.puls(ton, 0.4), 0.42); t += abst
            if st == "aufbau":   # Anstieg zum Ende des Abschnitts
                d = b - a; tt = np.arange(int(d * SR)) / SR; self.add(roh, a, np.sin(2 * np.pi * np.cumsum(220 + 600 * (tt / d) ** 2) / SR) * (tt / d) ** 2 * 0.22)
            if st == "froh":
                for s, m in enumerate([72, 76, 79, 84, 79, 76, 74, 79]):
                    if a + s * 0.45 < b: self.add(roh, a + s * 0.45, self.klavier(m, 1.4), 0.12)
        self.m += self.hall(roh, hall)
        self.abschnitte = abschnitte
        return abschnitte

    # ---------- Geräusche ----------
    def rausch(self, d, lo=200, hi=2000):
        x = self.rng.normal(0, 1, int(d * SR)); X = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); X[(fr < lo) | (fr > hi)] = 0
        y = np.fft.irfft(X, len(x)); return y / (np.abs(y).max() + 1e-9)
    def sweep(self, f0, f1, d):
        t = np.arange(int(d * SR)) / SR; fr = f0 * (f1 / f0) ** (t / d); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(d, 0.01, d * 0.5)
    def klick(self, g=1.0):
        k = int(0.03 * SR); return self.rng.normal(0, 1, k) * np.exp(-np.arange(k) / SR * 220) * g
    def brumm(self, d, fr=50):
        t = np.arange(int(d * SR)) / SR; return (np.sin(2*np.pi*fr*t) + 0.5*np.sin(2*np.pi*fr*2*t) + 0.09*np.sign(np.sin(2*np.pi*fr*3*t))) * env(d, 0.2, 0.2)
    def knurren(self, d, g=1.0):
        t = np.arange(int(d * SR)) / SR; fr = 55 + 10 * np.sin(2 * np.pi * 3 * t); y = np.sin(2 * np.pi * np.cumsum(fr) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * t))
        return (y + self.rausch(d, 80, 400) * 0.3) * env(d, 0.15, 0.3) * g
    def boom(self, d=2.5):
        t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * (60 - 30 * t / d) * t) * np.exp(-t * 2.2) + self.rausch(d, 30, 3000) * np.exp(-t * 4) * 0.8
    def zisch(self, d=0.4): return self.rausch(d, 2000, 9000) * env(d, 0.01, 0.25)
    def piep(self, fr=2200, d=0.12):
        t = np.arange(int(d * SR)) / SR; return np.sin(2 * np.pi * fr * t) * env(d, 0.005, 0.02)
    def sirene(self, d=1.2):
        t = np.arange(int(d * SR)) / SR; fr = 700 + 500 * np.sin(np.pi * t / d); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(d, 0.05, 0.3)
    def glitzer(self, t0, dauer, dichte=8, g=0.035):
        t = t0
        while t < t0 + dauer: self.add(self.f, t, self.glocke(int(self.rng.integers(84, 100)), 0.8), g); t += self.rng.random() / dichte
    def jubel(self, t0, d):
        t = t0
        while t < t0 + d:
            k = int(0.03 * SR); self.add(self.f, t, self.rng.normal(0, 1, k) * np.exp(-np.arange(k) / SR * 120), 0.05); t += 0.03 + self.rng.random() * 0.05
        self.add(self.f, t0, self.rausch(d, 300, 3000) * env(d, 0.4, 0.8), 0.06)
    def voegel(self, t0, d):
        t = t0
        while t < t0 + d:
            dd = 0.12; tt = np.arange(int(dd * SR)) / SR; fr = 3000 + 1500 * np.sin(2 * np.pi * 18 * tt)
            self.add(self.f, t, np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(dd, 0.01, 0.05), 0.03); t += 0.15 + self.rng.random() * 0.5
    def schritte(self, t0, d, abst=0.32, g=0.08):
        t = t0
        while t < t0 + d: self.add(self.f, t, self.klick(1.0) * 0.6, g); self.add(self.f, t, self.puls(40, 0.08) * 0.4, g); t += abst   # getrennt: Klick und Puls sind unterschiedlich lang (24.11.)
    def uhr(self, t0, d, g=0.08):
        for i in range(int(d)): self.add(self.f, t0 + i, self.klick(1.0), g)
    def fx(self, t0, y, g=1.0): self.add(self.f, t0, y, g)
    def jumpscare(self, t0, g=1.0, halten=0.0, art="hell"):
        """Jumpscare-Schrei (Jonathan 24.11.: laut und gruselig, sehr hochwertig). Schichten: harter Anschlag, dissonantes Streicher-Kreischen
        mit Abwärtsrutsch, Schrei mit Vokal-Formanten, Metallschlag, Sub-Schlag, kurzer Hall. Eigene, ungedeckelte Spur – nur in Sprechpausen.
        Davor wird der Hintergrund 0,6 s fast still (Stille macht den Schreck). halten > 0: Schrei bleibt so viele Sekunden laut
        (Vorbild 24.11.: Gesicht bleibt ~1,3 s vor der Linse, der Schrei hält mit) und klingt erst dann aus."""
        n = len(self.m); a = max(0, int((t0 - 0.6) * SR)); b = min(n, int(t0 * SR))
        if b > a: k = np.linspace(1, 0.04, b - a); self.m[a:b] *= k; self.f[a:b] *= k
        rng = np.random.default_rng(13); d = max(2.2, halten + 1.2); t = np.arange(int(d * SR)) / SR
        def huelle(k): return np.exp(-t * k) if halten <= 0 else np.where(t < halten, 1.0 - 0.25 * t / halten, 0.75 * np.exp(-(t - halten) * 4))
        def band(x, lo, hi):
            X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x))
        anschlag = band(rng.standard_normal(len(t)), 2500, 12000) * np.exp(-t * 60)
        rutsch = 1 - 0.12 * (1 - np.exp(-t * 2.5)); trem = 1 + 0.35 * np.sin(2 * np.pi * 9 * t)
        streicher = sum(sum(np.sin(2 * np.pi * f0 * h * np.cumsum(rutsch) / SR) / h for h in (1, 2, 3, 5)) for f0 in (1046.5, 1108.7, 1174.7, 1244.5, 1661.2)) / 9
        streicher = streicher * trem * huelle(1.6) * (1 - np.exp(-t * 300))
        rau = rng.standard_normal(len(t)); schrei = sum(band(rau, f - bw, f + bw) * a2 for f, bw, a2 in ((820, 120, 1.0), (1180, 150, 0.8), (2900, 300, 0.5), (3400, 350, 0.3)))
        schrei = schrei / (np.abs(schrei).max() + 1e-9) * huelle(2.2) * (1 - np.exp(-t * 200)) * (1 + 0.25 * np.sin(2 * np.pi * 6 * t))
        metall = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * (3 + i)) for i, f in enumerate((317, 529, 863, 1397, 2251))) / 5
        sub = np.sin(2 * np.pi * (55 * np.exp(-t * 1.8) + 30) * t) * np.exp(-t * 3.5)
        y = 0.55 * anschlag + 0.8 * streicher + 0.75 * schrei + 0.35 * metall + 1.0 * sub
        if art == "dunkel":
            # Jonathan 24.11. (Vorbild-TikTok): tief, dröhnend, dicht – viel Bass, Brüllen im Mittenbereich, kaum Höhen, gesättigt
            h = huelle(1.4); vib = 1 + 0.03 * np.sin(2 * np.pi * 5.5 * t) + 0.02 * band(rng.standard_normal(len(t)), 3, 25) * 8
            f0 = (430 * np.exp(-t * 0.9) + 250) * vib; ph = 2 * np.pi * np.cumsum(f0) / SR
            stimme = sum(np.sin(k * ph) / k ** 0.9 for k in range(1, 14)) * (1 + 0.6 * np.sin(2 * np.pi * 31 * t))      # Säge + Knurren (31 Hz)
            bruell = sum(band(stimme, fc - bw, fc + bw) * a2 for fc, bw, a2 in ((650, 200, 1.0), (1100, 250, 1.1), (1450, 250, 0.8), (2400, 400, 0.45), (380, 120, 0.6)))
            bruell = bruell / (np.abs(bruell).max() + 1e-9) + 0.45 * band(rau, 300, 2200) / (np.abs(band(rau, 300, 2200)).max() + 1e-9)
            rumpeln = band(rng.standard_normal(len(t)), 25, 110); rumpeln /= np.abs(rumpeln).max() + 1e-9
            tief = sum(np.sin(2 * np.pi * f1 * np.cumsum(rutsch) / SR) for f1 in (196.0, 207.7, 233.1, 246.9)) / 4 * trem
            schlag = np.sin(2 * np.pi * (70 * np.exp(-t * 4) + 32) * t) * np.exp(-t * 2.2) + band(rng.standard_normal(len(t)), 60, 1500) * np.exp(-t * 25) * 0.8
            y = (1.2 * bruell + 0.55 * rumpeln + 0.45 * tief) * h * (1 - np.exp(-t * 250)) + 1.3 * schlag
            y = np.tanh(4.2 * y / (np.abs(y).max() + 1e-9)); y = band(y, 20, 6500)                                    # Sättigung = dicht wie im Vorbild
        ir = rng.standard_normal(int(1.1 * SR)) * np.exp(-np.arange(int(1.1 * SR)) / SR * 5); hall = np.convolve(y, ir)[:len(y)] / 40
        y = y + 0.35 * hall; y = y / np.abs(y).max()
        self.add(self.js, t0, y, g)
    def kartenToene(self, zeile_frage, woerter):
        """Mitmach-Frage: leise Fläche + Ton pro Antwortkarte (woerter: Wort in der Zeile nach der Frage, je Karte)."""
        self.add(self.m, self.Z[zeile_frage] - 0.3, self.flaeche([57, 60, 64, 69], self.DAUER - self.Z[zeile_frage] + 0.5, hell=4, a=0.8, r=1.2), 0.22)
        for w in woerter: self.fx((self.wz(w, zeile_frage + 1) if w else self.Z[zeile_frage + 1]) - 0.15, self.glocke(88, 1.2), 0.08)

    # ---------- Mischung ----------
    @staticmethod
    def _lufs(x):
        """Integrierte Lautheit (EBU R128) über ffmpeg."""
        import subprocess, tempfile
        with tempfile.TemporaryDirectory() as d:
            sf.write(d + "/a.wav", x.astype(np.float32), SR)
            o = subprocess.run(["ffmpeg", "-v", "info", "-i", d + "/a.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        return float(o.rsplit("I:", 1)[1].split("LUFS")[0])

    def mischen(self, stimme_pfad=None, ziel=None, abstand=None, musik_laut=None):
        """Stimme + Musik + Geräusche. Jonathan 23.11.: Stimme war zu leise gegenüber dem Hintergrund. Seitdem wird der
        Hintergrund (Musik + Geräusche) automatisch so gepegelt, dass die Stimme `abstand` LU (Standard 12, wie im
        Vorbild) lauter ist. In Sprechpausen kommt die Musik um bis zu 6 dB hoch, Geräusch-Spitzen bleiben unter der Stimme.
        musik_laut: alter fester Faktor (Folge 1), nur noch für alte Folgen."""
        stimme_pfad = stimme_pfad or os.environ.get("STIMME", "stimme_final.wav"); ziel = ziel or os.environ.get("MIX", "mix.wav")
        st, sr2 = sf.read(stimme_pfad, dtype="float64"); st = st.mean(1) if st.ndim > 1 else st
        assert sr2 == SR; stimme = np.zeros(self.n); stimme[:min(self.n, len(st))] = st[:self.n]
        def glatt(x, s):   # gleitender Mittelwert über s Sekunden (wie np.convolve(..., "same"), aber O(n))
            k = max(1, int(s * SR)); c = np.concatenate([[0.0], np.cumsum(x)]); a = np.arange(len(x)) - k // 2
            lo = np.clip(a, 0, len(x)); hi = np.clip(a + k, 0, len(x)); return (c[hi] - c[lo]) / k
        db = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
        if musik_laut is not None:   # altes Verhalten (Folge 1)
            hk = glatt(np.abs(stimme), 0.25); duck = 1 - 0.6 * np.clip(hk / (hk.max() * 0.25), 0, 1)
            mix = stimme + self.m * musik_laut * duck + self.f * 0.9 * (0.5 + 0.5 * duck)
        else:
            abstand = float(abstand if abstand is not None else os.environ.get("ABSTAND", 12))
            hk = glatt(np.abs(stimme), 0.3); spricht = np.clip(hk / (np.percentile(hk[hk > 1e-4], 50) * 0.5 + 1e-9), 0, 1)
            spricht = glatt(spricht, 0.35)                       # weiches Ein- und Ausblenden
            # 29.11.: nur noch −3 dB unter der Stimme (vorher −6 dB) – die Musik läuft gleichmäßiger durch wie im Original
            # 14.12. (Jonathan: „Musik flüssiger“): beim festen Hintergrundsound kaum noch Ducking (−1 dB, langsam über 1,5 s statt
            # −3 dB je Zeile) – die Musik läuft gleichmäßig durch, den Abstand 12 LU macht der feste Gesamtfaktor g.
            if hasattr(self, "bett_st"): duck = 1 - 0.11 * glatt(spricht, 1.5)
            else: duck = 1 - 0.5 * spricht
            musik = self.m * duck; fx = self.f * (0.6 + 0.4 * duck); bett = musik + fx
            g = 10 ** ((self._lufs(stimme) - abstand - self._lufs(bett)) / 20)
            # Geräusch-Spitzen: kurzzeitiger Pegel (0,4 s) nie über Stimme −3 dB – seit 14.12. nur die Geräusche absenken, nicht die Musik
            w = int(0.4 * SR); ref = np.sqrt(np.mean(stimme[np.abs(stimme) > 0.02] ** 2)) * 10 ** (-3 / 20)
            kurz = np.sqrt(glatt((bett * g) ** 2, 0.4)) + 1e-9; spitzen = np.minimum(1.0, glatt(np.minimum(1.0, ref / kurz), 0.1))
            leise = getattr(self, "leise", 1.0)   # 30.12.: der feste Song läuft 6 dB leiser, Geräusche behalten ihren Pegel
            musik = musik * leise; bett = (musik + fx * spitzen) * g
            if hasattr(self, "bett_st"):   # Stereo: Musik in Stereo, Stimme und Geräusche mittig (Stimme unverändert)
                mono_rest = (self.m - self.bett_st.mean(1)) * duck * g * leise + fx * spitzen * g
                mix = stimme[:, None] + self.bett_st * (duck * g * leise)[:, None] + mono_rest[:, None]
            else:
                mix = stimme + bett
            ls = self._lufs(stimme); print(f"   Abstand Stimme–Musik: {ls - self._lufs(musik * g):.1f} LU (Ziel rund {abstand - 20 * np.log10(leise):.0f}), Stimme–Hintergrund mit Geräuschen: {ls - self._lufs(bett):.1f} LU")
        if np.abs(self.js).max() > 0:   # Jumpscare-Spur: so laut wie die Stimmspitzen, ungedeckelt
            js = self.js * (np.percentile(np.abs(stimme[np.abs(stimme) > 0.02]), 99.5) * 1.1); mix = mix + (js[:, None] if mix.ndim == 2 else js)
        spitze = np.abs(mix).max()
        # 24.11. abends: kein weicher Begrenzer mehr (veränderte die Stimme), nur noch gleichmäßige Verstärkung
        mix *= 0.9 / np.abs(mix).max()
        sf.write(ziel, mix.astype(np.float32), SR)
        v = np.abs(stimme) > 0.02
        print(f"{ziel}: {self.DAUER:.2f} s, Stimme {db(stimme[v]):.1f} dB, Hintergrund unter Stimme {db(((mix.mean(1) if mix.ndim == 2 else mix) - stimme * 0.9 / spitze)[v]):.1f} dB" + (" (stereo)" if mix.ndim == 2 else ""))
