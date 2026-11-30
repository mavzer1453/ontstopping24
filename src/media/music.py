"""Zelfgemaakte achtergrondmuziek + geluidjes (geen auteursrechten): 22,4 s, 44,1 kHz stereo WAV."""
import numpy as np, wave, sys

SR = 44100
DUR = 22.4
N = int(SR * DUR)
t = np.arange(N) / SR
out = np.zeros(N)

BPM = 112
beat = 60 / BPM
bar = 4 * beat

def note(f):  # midi -> Hz
    return 440 * 2 ** ((f - 69) / 12)

def env(n, a=0.01, r=0.3):
    e = np.ones(n)
    ai = max(1, int(a * SR)); ri = max(1, int(r * SR))
    e[:ai] = np.linspace(0, 1, ai)
    e[-ri:] *= np.linspace(1, 0, ri)
    return e

def add(sig, start):
    i = int(start * SR)
    if i >= N: return
    j = min(N, i + len(sig))
    out[i:j] += sig[: j - i]

def tone(freq, dur, harm=(1, .5, .25), a=.01, r=.2, vib=0):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = sum(h * np.sin(2 * np.pi * freq * (k + 1) * tt + vib * np.sin(2 * np.pi * 5 * tt)) for k, h in enumerate(harm))
    return s * env(n, a, r)

# Akkoorden C - G - Am - F (vrolijk, eenvoudig)
chords = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]
bass = [36, 31, 33, 29]
nbars = int(DUR / bar) + 1
for b in range(nbars):
    c = chords[b % 4]; t0 = b * bar
    # zachte pad
    for m in c:
        add(0.05 * tone(note(m), bar, harm=(1, .3, .1), a=.25, r=.4), t0)
    # bas op tel 1 en 3
    for k in (0, 2):
        add(0.16 * tone(note(bass[b % 4]), beat * 1.5, harm=(1, .4), a=.005, r=.25), t0 + k * beat)
    # arpeggio in achtsten
    seq = [c[0] + 12, c[1] + 12, c[2] + 12, c[1] + 12]
    for k in range(8):
        add(0.045 * tone(note(seq[k % 4]), beat / 2, harm=(1, .2), a=.003, r=.18), t0 + k * beat / 2)

# drums: kick op elke tel, hi-hat op de achtsten, clap op 2 en 4
rng = np.random.default_rng(7)
def kick():
    n = int(.25 * SR); tt = np.arange(n) / SR
    f = 110 * np.exp(-tt * 18) + 45
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
def hat():
    n = int(.05 * SR); s = rng.standard_normal(n)
    s = np.diff(np.concatenate([[0], s]))  # hoogdoorlaat
    return s * np.exp(-np.arange(n) / SR * 70)
def clap():
    n = int(.15 * SR); s = rng.standard_normal(n)
    return s * np.exp(-np.arange(n) / SR * 25)
start_drums = 2.6  # drums starten na de intro
k = 0
while start_drums + k * beat / 2 < DUR - 2.0:
    tt0 = start_drums + k * beat / 2
    if k % 2 == 0: add(0.35 * kick(), tt0)
    add(0.035 * hat(), tt0)
    if k % 4 == 2: add(0.06 * clap(), tt0)
    k += 1

# --- geluidseffecten ---
# telefoon (stap 1, vanaf 2,6 s): twee korte belletjes
for s0 in (2.85, 3.55):
    for kk in range(6):
        add(0.12 * tone(1320 if kk % 2 == 0 else 1100, .05, harm=(1, .3), a=.002, r=.01), s0 + kk * .055)
# bus rijdt weg/aan (stap 2 en 6): zacht motorgeronk
def engine(start, dur, up=True):
    n = int(dur * SR); tt = np.arange(n) / SR
    f = (70 + 50 * (tt / dur)) if up else (90 + 70 * (tt / dur))
    s = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.5 + rng.standard_normal(n) * .2
    s = np.convolve(s, np.ones(40) / 40, mode="same")
    add(0.10 * s * env(n, .3, .5), start)
engine(5.4, 2.2)
engine(2.6 + 5 * 2.7 + 0.25, 2.2, up=False)
# tok tok (stap 3 begint op 8,0 s)
def knock():
    n = int(.09 * SR); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * 180 * tt) + .5 * rng.standard_normal(n) * np.exp(-tt * 120)) * np.exp(-tt * 45)
add(0.55 * knock(), 8.25); add(0.55 * knock(), 8.45)
# waterstraal (stap 4 begint op 10,7 s): ruis
n = int(1.4 * SR); s = rng.standard_normal(n); s = np.convolve(s, np.ones(6) / 6, mode="same")
add(0.05 * s * env(n, .1, .4), 10.8)
# 'ding' bij blije klant (stap 5 begint op 13,4 s)
add(0.18 * tone(note(84), .8, harm=(1, .4, .2), a=.002, r=.7), 13.45)
add(0.14 * tone(note(88), .8, harm=(1, .4, .2), a=.002, r=.7), 13.6)

# master: fade in/out, normaliseren
fade_in = int(.6 * SR); fade_out = int(1.8 * SR)
out[:fade_in] *= np.linspace(0, 1, fade_in)
out[-fade_out:] *= np.linspace(1, 0, fade_out)
out = np.tanh(out * 1.4)
out = out / np.max(np.abs(out)) * 0.6
stereo = np.stack([out, np.roll(out, 60)], axis=1)
data = (stereo * 32767).astype(np.int16)
with wave.open(sys.argv[1] if len(sys.argv) > 1 else "music.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())
print("ok", DUR)
