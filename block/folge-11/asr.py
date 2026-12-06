# Spracherkennung über eine Tonspur, Zeile für Zeile gegen den Text (Endkontrolle #47). Aufruf: python3 asr.py <wav> [plan.json] [de|en]
import sys, json, re, difflib
from faster_whisper import WhisperModel
wav = sys.argv[1]; plan = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "plan_final.json")); sp = sys.argv[3] if len(sys.argv) > 3 else "de"
m = WhisperModel("small", device="cpu", compute_type="int8")
import subprocess, numpy as np
pcm = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
segs, info = m.transcribe(pcm, language=None, word_timestamps=True, beam_size=5)
W = [w for s in segs for w in s.words]; print("erkannte Sprache:", info.language, round(info.language_probability, 2))
norm = lambda s: re.sub(r"[^a-zäöüß0-9 ]", "", s.lower().replace("-", " "))
schlecht = 0
for i, z in enumerate(plan["zeilen"]):
    a, b = z["start"] - 0.15, z["start"] + z["dauer"] + 0.15
    hyp = " ".join(w.word for w in W if a <= (w.start + w.end) / 2 <= b); ref = re.sub(r"^\w+:\s*", "", z["text"])
    r = difflib.SequenceMatcher(None, norm(ref), norm(hyp)).ratio(); schlecht += r < 0.75
    print(f"{i:2d} {r:.2f} {'OK ' if r >= 0.75 else '!! '} {ref}  |  {hyp.strip()}")
print("Zeilen unter 0.75:", schlecht)
