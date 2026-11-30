#!/bin/sh
# Build Peta Dunia Bohong — 3D Map Explainer, 50 s, 1080x1920, 24 fps.
# Full rebuild from source: mix audio, events, render frames, mux, checks.
set -e
LIB=/home/hatch/workspace/skills-source/lemo-opuscar
cd "$(dirname "$0")"
export TMPDIR="$PWD/out/.tmp"
mkdir -p out/.tmp out/frames stills

# 1. audio: voice (WING) + Openverse bed + procedural foley -> out/mix-full.wav + subtitles_id.srt
"$LIB/.venv/bin/python" mix.py "$LIB"

# 2. events: export window.EV (also a smoke test that index.html loads clean)
node "$LIB/core/render/events.mjs" .

# 3. picture: render 50 s vertical 1080x1920 @ 24 fps (3 workers)
node "$LIB/core/render/video.mjs" . --size 1080x1920 --fps 24 --workers 3

# 4. mux: JPEG frames + mix -> mp4, two-pass loudnorm to -14 LUFS
sh "$LIB/core/render/mux.sh" out/video.mp4 out/mix-full.wav peta-dunia-bohong.mp4 24 1

# 5. checks: loudness + blackdetect (review loop, TECHNIQUE.md §8)
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 peta-dunia-bohong.mp4
ffmpeg -i peta-dunia-bohong.mp4 -af ebur128=framelog=verbose -f null - 2>&1 | grep -E "Integrated|True Peak" | tail -2
ffmpeg -i peta-dunia-bohong.mp4 -vf blackdetect=d=0.5:pix_th=0.05 -f null - 2>&1 | grep -c black_start || true

# 6. readcheck (every on-screen text fully in frame long enough to read)
node "$LIB/core/render/readcheck.mjs" . > out/readcheck.txt && echo "readcheck ok" || { tail -20 out/readcheck.txt; exit 1; }

# 7. poster: the drag mid-way (28.0 s), no subtitles
node "$LIB/core/render/still.mjs" . 28.0 --size 1080x1920 --q nosubs=1 --out out/poster > /dev/null
ffmpeg -v error -y -i out/poster/t_28.0.jpg -q:v 4 poster.jpg
cp poster.jpg stills/styleframe.jpg
echo "BUILD OK: peta-dunia-bohong.mp4"
