#!/usr/bin/env bash
# Rebuilds the "See what is possible" clips of the system pages (_src/case-pages/systems.py).
#
# Source: the marketing workspace's 28-11-2026 demos project (see the local CLAUDE.md) (working software we built, test data, publish-safe:
# no pitch-client name, title-bar licence label and user name covered). The site needs them without the
# English step captions, corner logo and end card, so first render clean copies with that project's own
# compositor from its edit lists, minus "captions", plus "no_logo", minus "endcard"; src/events made
# absolute so the edit lists can live elsewhere:
#     python Work/scripts/compose.py v<N>_clean.json v<N>_clean.mp4        (N = 1 weld map, 2 design review, 3 robot cell)
# Then, from the repo root:
#     bash _src/case-pages/systems-media.sh "<folder with v1_clean.mp4, v2_clean.mp4, v3_clean.mp4>"
# Each clip: one stretch of the take, sped up, cropped from 16:9 to the card's 16:10 (centre), 960x600,
# no audio; its .webp is the first frame (poster). Times are in the clean renders (no hook text there).
set -euo pipefail
SRC="${1:?usage: systems-media.sh <clean renders dir>}"
clip() {  # src t0 t1 speed out [crop w:h:x:y, default the centre 16:10 of a 1920x1080 take]
  local crop="${6:-1728:1080:96:0}"
  ffmpeg -v error -y -ss "$2" -to "$3" -i "$SRC/$1" -an -map_metadata -1 \
    -vf "setpts=(PTS-STARTPTS)/$4,fps=30,crop=$crop,scale=960:600:flags=lanczos,format=yuv420p" \
    -c:v libx264 -preset veryslow -crf 30 -movflags +faststart "video/$5.mp4"
  ffmpeg -v error -y -i "video/$5.mp4" -frames:v 1 -c:v libwebp -quality 80 -map_metadata -1 "video/$5.webp"
}
clip v1_clean.mp4 4.0 19.8 1.4 sys-weld-map         # Inventor: Publish Weld Map, then the numbered map
clip v2_clean.mp4 3.6 29.3 2.0 sys-design-review    # publish for review, the customer's comment, the pin in Inventor
clip v3_clean.mp4 3.5 26.6 2.0 sys-robot-cell       # pick part and cell, PowerMill builds the robot job, checks
clip v4_clean.mp4 3.5 35.7 2.6 sys-order-desk       # standalone page: shop board, a part measured in 3D, its drawing, back to the board
# The mould plate builder (marketing 15-10-2026 project, its Final video, copied into the same folder as
# "mold plate builder.mp4"): the plan and 3D panes only, above the burned-in captions; the title card and the empty plate are skipped, so the poster already shows holes.
clip "mold plate builder.mp4" 19 55 3 sys-plate-builder 1125:703:390:180
# The element dossier (standalone page, p3) comes ready from the marketing 17-12-2026 project: its compositor
# renders the 960x600 card itself (Work/b_card.json: no captions, no logo). Copy "Final/<date> Inspection
# report on the model - website card.mp4" and its "poster.webp" to video/sys-element-dossier.mp4 / .webp.
ls -l video/sys-*
