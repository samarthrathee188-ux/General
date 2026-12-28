"""The three hardest sounds of the film as short files, and what can be measured about them without ears.

    python t_snd.py <out dir> [--heard]      # crowd.wav, cloth.wav, stone.wav and a picture of each (time across, 60 Hz to 12 kHz up)

--heard also asks the speech recogniser of voicecheck.py for words in the crowd: there must be none. Levels are against each other, not against the voice.
"""
import sys
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, str(Path(__file__).resolve().parent))
from snd import *

db = lambda v: 20 * np.log10(np.maximum(v, 1e-9))
mono = lambda y: y if y.ndim == 1 else y.mean(1)
def lev(y, w=.05): n = int(w * SR); m = mono(y); m = m[:len(m) // n * n].reshape(-1, n).astype(np.float64); return np.sqrt((m ** 2).mean(1))
phone = lambda y: filt(mono(y), 300, 0, 8)                 # what a telephone's loudspeaker has left: nothing under 300 Hz
def centroid(y, lo=60): m = mono(y); s = np.abs(np.fft.rfft(m * np.hanning(len(m)))) ** 2; f = np.fft.rfftfreq(len(m), 1 / SR); k = f > lo; return float((s[k] * f[k]).sum() / s[k].sum())
def share(y, a, b): m = mono(y); s = np.abs(np.fft.rfft(m)) ** 2; f = np.fft.rfftfreq(len(m), 1 / SR); return float(s[(f >= a) & (f < b)].sum() / s.sum())
def again(y, lo=.25):
    """Does the loudness repeat itself? The highest likeness of the curve with itself, `lo` seconds or more later. A loop is near 1."""
    e = lev(y, .01); e = np.log(e + e.max() * 1e-3); e -= np.convolve(np.pad(e, 50, "edge"), np.ones(101) / 101, "valid"); best = (0, 0)
    for k in range(int(lo * 100), len(e) // 2): c = float(np.corrcoef(e[k:], e[:-k])[0, 1]); best = max(best, (c, k / 100))
    return best
def picture(y, path, sec=None):
    from PIL import Image
    m = mono(y); n = 2048; h = max(64, len(m) // 1500); w = np.hanning(n); pad = np.concatenate([np.zeros(n // 2), m, np.zeros(n)]); K = len(m) // h; S = np.stack([np.abs(np.fft.rfft(pad[i * h:i * h + n] * w)) for i in range(K)], 1); f = np.fft.rfftfreq(n, 1 / SR)
    rows = np.geomspace(12000, 60, 420); I = np.stack([S[int(np.argmin(np.abs(f - r)))] for r in rows]); I = db(I / S.max()); I = np.clip((I + 72) / 72, 0, 1); Image.fromarray((255 * np.stack([I ** .8, I ** 1.5, .25 + .55 * I * (1 - I) * 2], 2)).clip(0, 255).astype(np.uint8)).resize((1500, 420)).save(path)
def save(y, name, out): z = y / np.abs(y).max() * .8; sf.write(out / f"{name}.wav", z, SR, subtype="PCM_16"); picture(z, out / f"{name}.png"); return z

def main():
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    c = save(shout(), "crowd", out); a, t = again(c); 
    print(f"crowd  {len(c) / SR:.1f} s, crest {db(np.abs(c).max() / rms(c)):.1f} dB, middle of the sound {centroid(c):.0f} Hz, 500 to 4000 Hz holds {share(c, 500, 4000):.0%}, 2 to 5 kHz {share(c, 2000, 5000):.0%} (the narrator has 8%), loudness from one twentieth of a second to the next +-{np.std(db(lev(c))[4:-4]):.1f} dB, repeats itself {a:.2f} (after {t:.2f} s), telephone keeps {db(rms(phone(c)) / rms(mono(c))):+.1f} dB, left and right alike {np.corrcoef(c[:, 0], c[:, 1])[0, 1]:.2f}")
    k = save(going(), "cloth", out); L = [np.sqrt((phone(k)[int(i * .635 * SR):int((i + 1) * .635 * SR)].astype(np.float64) ** 2).mean()) for i in range(10)]; C = [centroid(k[int(i * .635 * SR):int((i + 1) * .635 * SR)], 300) for i in range(10)]
    print("cloth  each drag against the first, dB: " + " ".join(f"{db(x / L[0]):+.0f}" for x in L) + "\n       and the middle of it, Hz:          " + " ".join(f"{x:.0f}" for x in C))
    s = save(fall(), "stone", out); e = lev(s, .01); pk = e.max(); on = int(np.argmax(e > pk * .1)); print(f"stone  from a tenth to full in {(int(np.argmax(e)) - on) * 10} ms, 20 dB down after {int(np.argmax(e[int(np.argmax(e)):] < pk * .1)) * 10} ms, 30 to 120 Hz {share(s, 30, 120):.0%}, 200 to 900 Hz {share(s, 200, 900):.0%}, telephone keeps {db(loud(phone(s)) / loud(s)):+.1f} dB")
    if "--heard" in sys.argv:
        from faster_whisper import WhisperModel
        w = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
        for n, y in (("shout", c), ("glad", crowd(4, 26, "glad", 41, True)), ("laugh", laugh())):
            m = filt(mono(y), 0, 7500)[::3]; seg, inf = w.transcribe(m / np.abs(m).max() * .8, language="en", beam_size=3, condition_on_previous_text=False); seg = list(seg); print(f"heard in the {n}: " + ("; ".join(f"{g.text.strip()!r} (no speech {g.no_speech_prob:.2f}, sure {np.exp(g.avg_logprob):.2f})" for g in seg) or "nothing"))

# the three as the film uses them
def shout(d=3.2): y = crowd(d, 34, "shout", 151, wash=.4, near=9); return y
def laugh(): return crowd(2.0, 18, "laugh", 4, wash=.35, near=6)
def going(): return crawl(10, .635, .10, .66, .22, 90, "passage", .6)
if __name__ == "__main__": main()
