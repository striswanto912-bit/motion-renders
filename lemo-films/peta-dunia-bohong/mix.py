#!/usr/bin/env python3
"""Mix for Peta Dunia Bohong (50 s, 3D Map Explainer).
Voice (ElevenLabs WING) + Openverse bed + procedural foley.
Usage: python3 mix.py <LIB>   (LIB = lemo-opuscar repo root)
Writes out/mix-full.wav (48 kHz stereo, exactly 50.0 s) and subtitles_id.srt.
Ducking: bed drops under voice; near-silence windows 24.3-25.0 s (before
the drag) and 42.9-43.5 s (before the question). Balance by RMS: voice
~10 dB above music.
"""
import subprocess, sys, os, json
import numpy as np
import soundfile as sf
from scipy.signal import resample_poly
from scipy.ndimage import uniform_filter1d

LIB = sys.argv[1] if len(sys.argv) > 1 else "/home/hatch/workspace/skills-source/lemo-opuscar"
sys.path.insert(0, os.path.join(LIB, "core", "audio"))
from sfx import SR, click, whoosh, thump, ding, pop, compress, limit, add

ROOT = os.path.dirname(os.path.abspath(__file__))
DUR = 50.0
N = int(DUR * SR)

# voice placement + subtitle text — single source of truth: voice/cues.json
CUES = json.load(open(os.path.join(ROOT, "voice", "cues.json")))
LINES = [(c["id"], c["t0"], c["text"]) for c in CUES]
# foley events (s) — matches window.EV in index.html
FOLEY = [
    (2.0,  lambda: ding(0.7), 0.0),            # pin on the globe/map
    (4.0,  lambda: click(1.0, 0.5), 0.0),      # numbers tick in
    (5.0,  lambda: click(1.1, 0.5), 0.0),
    (8.5,  lambda: thump(0.9, 70), 0.0),       # 14x verdict
    (8.5,  lambda: ding(0.7), 0.0),
    (13.3, lambda: whoosh(0.8, 0.5), 0.0),     # rhumb lines ignite
    (13.9, lambda: click(1.0, 0.5), 0.0),
    (14.5, lambda: click(1.1, 0.5), 0.0),
    (24.0, lambda: whoosh(0.6, 0.35), 0.0),    # equator line
    (25.0, lambda: whoosh(1.5, 0.6), 0.0),     # the drag starts
    (27.3, lambda: pop(0.3), 0.0),             # shrink
    (31.2, lambda: ding(0.7), 0.0),            # Indonesia comparison
    (38.5, lambda: whoosh(0.8, 0.5), 0.0),     # back to the world map
    (43.5, lambda: whoosh(1.2, 0.5), 0.0),     # rise to the globe
    (47.5, lambda: ding(0.7), 0.0),            # end card
]
SILENCE = [(24.3, 25.0), (42.9, 43.5)]   # scripted near-silence windows (bed dips)

def load_mono(path, sr_target=SR):
    x, sr = sf.read(path, dtype="float32")
    if x.ndim > 1:
        x = x.mean(axis=1)
    if sr != sr_target:
        x = resample_poly(x, sr_target, sr).astype(np.float32)
    return x

def rms(x):
    return float(np.sqrt(np.mean(x ** 2))) if len(x) else 0.0

def set_rms(x, target):
    r = rms(x)
    return x * (target / r) if r > 0 else x

# ---- music bed: Openverse "Harmonic Ambient Classical Theme" by TheoJT (CC BY) ----
bed_raw = os.path.join(ROOT, "audio", "bed_theojt.mp3")
bed_wav = os.path.join(ROOT, "out", "_bed.wav")
os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", bed_raw,
                "-ar", str(SR), "-ac", "1", "-t", str(DUR), bed_wav], check=True)
bed = load_mono(bed_wav)
bed = set_rms(bed, 0.05)
bed = bed[:N] if len(bed) >= N else np.pad(bed, (0, N - len(bed)))

# ---- ducking envelope for the bed: 1.0 open, 0.5 under voice, 0.04 silence ----
gain = np.ones(N, dtype=np.float32)
voice_spans = []
for lid, start, _ in LINES:
    info = sf.info(os.path.join(ROOT, "voice", f"{lid}.wav"))
    voice_spans.append((start, start + info.frames / info.samplerate))
for s, e in voice_spans:
    gain[int(s * SR):int(e * SR)] = 0.5
for s, e in SILENCE:
    gain[int(s * SR):int(e * SR)] = 0.04
gain = uniform_filter1d(gain, size=int(0.1 * SR)).astype(np.float32)
mix = np.zeros((N, 2), dtype=np.float32)
mix[:, 0] = bed * gain
mix[:, 1] = bed * gain

# ---- voice: compress, balance to RMS 0.16, place ----
for lid, start, _ in LINES:
    p = os.path.join(ROOT, "voice", f"{lid}.wav")
    x = load_mono(p)
    x = compress(x)
    x = set_rms(x, 0.16)
    add(mix, x, start, gain=1.0, pan=0.0)

# ---- foley ----
for at, fn, pan in FOLEY:
    add(mix, fn(), at, gain=1.0, pan=pan)

# ---- master ----
mix[:, 0] = limit(mix[:, 0], ceil=0.89)
mix[:, 1] = limit(mix[:, 1], ceil=0.89)
out = os.path.join(ROOT, "out", "mix-full.wav")
sf.write(out, mix, SR, subtype="PCM_16")
print(f"wrote {out}  dur={len(mix)/SR:.2f}s  peak={np.abs(mix).max():.3f}  rms={rms(mix):.4f}")

# ---- subtitles (same timings as the mix) ----
def ts(s):
    ms = int(round(s * 1000))
    return f"{ms//3600000:02d}:{(ms//60000)%60:02d}:{(ms//1000)%60:02d},{ms%1000:03d}"
srt = []
for i, c in enumerate(CUES, 1):
    srt.append(f"{i}\n{ts(c['t0'])} --> {ts(c['t1'])}\n{c['text']}\n")
with open(os.path.join(ROOT, "subtitles_id.srt"), "w") as f:
    f.write("\n".join(srt))
print("wrote subtitles_id.srt with", len(CUES), "cues")
