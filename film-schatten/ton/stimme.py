"""Spricht alle Zeilen aus drehtext.py mit einer geklonten Hörprobe (Qwen3-TTS Base, läuft lokal, kein Kontingent).

python ton/stimme.py <probe.wav> <zielordner> [nummern] [saat]      MODELL=<Ordner des Base-Modells>
"""
import os, sys, time
import numpy as np, soundfile as sf, torch
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from drehtext import T
PROBETEXT = 'Der stärkste Junge meiner Schule hat gerade seinen Wolf auf mich gehetzt. Also habe ich „Sitz“ gesagt. Er heißt Konrad Falk. Rang Stern. Er zündet ständig Streichhölzer an, weil er glaubt, das sieht cool aus. Und ich bin der Neue. Rang Kerze. Der niedrigste, den es gibt.'


def zuschneiden(a, sr, vor=.04, nach=.10):
    """Stille am Anfang und Ende weg, sonst bleibt die Aufnahme unverändert."""
    n = int(.01 * sr); e = np.sqrt(np.convolve(a * a, np.ones(n) / n, 'same')); i = np.nonzero(e > max(.006, e.max() * .02))[0]
    return a if not len(i) else a[max(0, i[0] - int(vor * sr)):i[-1] + int(nach * sr)]


def nummern(s):
    out = []
    for x in s.split(','): a, _, b = x.partition('-'); out += list(range(int(a), int(b or a) + 1))
    return [n for n in out if n in T]


if __name__ == '__main__':
    from qwen_tts import Qwen3TTSModel
    probe, ziel = sys.argv[1:3]; nrn = nummern(sys.argv[3]) if len(sys.argv) > 3 else list(T); saat = int(sys.argv[4]) if len(sys.argv) > 4 else 11; os.makedirs(ziel, exist_ok=True)
    torch.set_num_threads(int(os.environ.get('KERNE', 4))); t = time.time(); m = Qwen3TTSModel.from_pretrained(os.environ['MODELL'], device_map='cpu', dtype=torch.bfloat16); print('geladen %.0f s' % (time.time() - t), flush=True)
    p = m.create_voice_clone_prompt(ref_audio=probe, ref_text=PROBETEXT); ges = 0
    for nr in nrn:
        pfad = os.path.join(ziel, '%03d%s.wav' % (nr, '' if saat == 11 else '_s%d' % saat))
        if os.path.exists(pfad): continue
        tx = T[nr][0]; torch.manual_seed(saat * 1000 + nr); t = time.time(); w, sr = m.generate_voice_clone(text=tx, language='German', voice_clone_prompt=p, temperature=.75, subtalker_temperature=.75, max_new_tokens=int(60 + 13 * (1.9 + len(tx) / 10.5)))
        a = zuschneiden(np.asarray(w[0], dtype=np.float32), sr); sf.write(pfad + '.teil.wav', a, sr); os.replace(pfad + '.teil.wav', pfad); ges += len(a) / sr; print('%03d  %.1f s in %.0f s   %s' % (nr, len(a) / sr, time.time() - t, tx[:60]), flush=True)
    print('fertig, %.1f min Ton' % (ges / 60), flush=True)
