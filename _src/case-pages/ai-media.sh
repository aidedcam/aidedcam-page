#!/usr/bin/env bash
# Rebuilds the two 3D design clips of ai-automation.html (_src/case-pages/ai_data.py).
#
#     bash _src/case-pages/ai-media.sh "<Mandrel CAD build.mp4>" "<Flower pot mould build.mp4>"     from the repo root
#
# Sources: the owner's two build videos (1920x1080, our own test parts). Each clip opens on the finished
# model (so its poster, the first frame, shows it), then plays the build sped up: 960x600, 16:10, no audio.
set -euo pipefail
clip() {  # src finished0 finished1 build0 build1 speed cropx out
  ffmpeg -v error -y -i "$1" -an -map_metadata -1 -filter_complex \
    "[0:v]split[a][b];[a]trim=$2:$3,setpts=PTS-STARTPTS[f];[b]trim=$4:$5,setpts=(PTS-STARTPTS)/$6[g];[f][g]concat=n=2:v=1,fps=30,crop=1728:1080:$7:0,scale=960:600:flags=lanczos,format=yuv420p[v]" \
    -map "[v]" -c:v libx264 -preset veryslow -crf 29 -movflags +faststart "video/$8.mp4"
  ffmpeg -v error -y -i "video/$8.mp4" -frames:v 1 -c:v libwebp -quality 80 -map_metadata -1 "video/$8.webp"
}
clip "$1" 25.5 27.0 0.6 25.5 1.8 0 ai-mandrel
clip "$2" 70.2 71.7 2.2 70.2 2.8 60 ai-pot-mould
ls -l video/ai-*
