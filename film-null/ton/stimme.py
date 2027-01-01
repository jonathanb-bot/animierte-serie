"""Spricht alle Zeilen aus drehtext.py mit den entworfenen Stimmen (Qwen3-TTS, läuft lokal, kein Kontingent).

python ton/stimme.py <ordner mit proben figur_probe.wav> <zielordner> [nummern] [saat,saat,…]      MODELL=<Ordner des Base-Modells>
Jede Figur behält immer die Stimmfarbe ihrer Grundprobe ('ruhig'), nur die Spielweise kommt aus der Probe der Zeile (besetzung.R).
Die Aufnahmen werden nie bearbeitet, nur Stille am Rand fällt weg."""
import os, sys, time
import numpy as np, soundfile as sf
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from drehtext import T
from besetzung import B, R, lautschrift


def zuschneiden(a, sr, vor=.04, nach=.10):
    """Stille am Anfang und Ende weg, sonst bleibt die Aufnahme unverändert."""
    n = int(.01 * sr); e = np.sqrt(np.convolve(a * a, np.ones(n) / n, 'same')); i = np.nonzero(e > max(.006, e.max() * .02))[0]
    return a if not len(i) else a[max(0, i[0] - int(vor * sr)):i[-1] + int(nach * sr)]


def nummern(s):
    out = []
    for x in s.split(','): a, _, b = x.partition('-'); out += list(range(int(a), int(b or a) + 1))
    return [n for n in out if n in T and T[n][0]]


if __name__ == '__main__':
    import torch
    from qwen_tts import Qwen3TTSModel
    proben, ziel = sys.argv[1:3]; nrn = nummern(sys.argv[3] if len(sys.argv) > 3 else '1-999'); saaten = [int(x) for x in (sys.argv[4] if len(sys.argv) > 4 else '1,2,3').split(',')]; gruppe = int(os.environ.get('GRUPPE', 12)); os.makedirs(ziel, exist_ok=True)
    torch.set_num_threads(int(os.environ.get('KERNE', 4))); m = Qwen3TTSModel.from_pretrained(os.environ['MODELL'], device_map='cpu', dtype=torch.bfloat16); P = {}
    def probe(f, p):
        if (f, p) not in P:
            x = m.create_voice_clone_prompt(ref_audio='%s/%s_%s.wav' % (proben, f, p), ref_text=B[f][1][p][1])[0]
            if p != 'ruhig': x.ref_spk_embedding = probe(f, 'ruhig').ref_spk_embedding
            P[f, p] = x
        return P[f, p]
    for s in saaten:
        J = [(nr, lautschrift(nr, T[nr][0])) for nr in nrn if not os.path.exists('%s/%03d_s%d.wav' % (ziel, nr, s))]; J.sort(key=lambda j: len(j[1]))      # ähnlich lange Zeilen zusammen, spart Rechenzeit
        for i in range(0, len(J), gruppe):
            g = J[i:i + gruppe]; t = time.time(); torch.manual_seed(s * 1000 + g[0][0]); n = max(len(x) for _, x in g)
            w, sr = m.generate_voice_clone(text=[x for _, x in g], language=['German'] * len(g), voice_clone_prompt=[probe(T[nr][2], R.get(nr, 'ruhig')) for nr, _ in g], temperature=.8, subtalker_temperature=.8, max_new_tokens=int(50 + 13 * (2 + n / 8)))
            for (nr, _), x in zip(g, w): p = '%s/%03d_s%d.wav' % (ziel, nr, s); sf.write(p + '.teil.wav', zuschneiden(np.asarray(x, np.float32), sr), sr); os.replace(p + '.teil.wav', p)
            print('Saat %d: %d/%d, %.0f s für %.0f s Ton' % (s, i + len(g), len(J), time.time() - t, sum(len(x) for x in w) / sr), flush=True)
