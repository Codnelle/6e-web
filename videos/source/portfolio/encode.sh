#!/bin/bash
# Usage: encode.sh RAW.mp4 OUT_BASENAME [pingpong|dissolve]
# Makes a seamless web loop with a light grade, no audio, plus a poster.
#  pingpong: plays forward then reversed (camera-only moves).
#  dissolve: plays forward, then dissolves back to the first frame (shots with people).
set -e
IN=$1; OUT=$2; MODE=${3:-dissolve}; D=$(dirname "$0")/../../portfolio
G="scale=1280:-2,fps=30,eq=saturation=0.95:brightness=-0.02"
L=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
if [ "$MODE" = pingpong ]; then
  F="[0:v]$G,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1,format=yuv420p"
  ffmpeg -loglevel error -y -i "$IN" -filter_complex "$F" -an -c:v libx264 -crf 25 -preset slow -movflags +faststart "$D/$OUT.mp4"
else
  OFF=$(python3 -c "print(round($L-0.8,3))")
  F="[0:v]$G,setsar=1[v];[1:v]$G,setsar=1,trim=end=0.8,setpts=PTS-STARTPTS[s];[v][s]xfade=transition=fade:duration=0.8:offset=$OFF,format=yuv420p"
  FIRST=$(mktemp --suffix=.png); ffmpeg -loglevel error -y -i "$IN" -frames:v 1 "$FIRST"
  ffmpeg -loglevel error -y -i "$IN" -loop 1 -framerate 30 -t 1 -i "$FIRST" -filter_complex "$F" -an -c:v libx264 -crf 25 -preset slow -movflags +faststart "$D/$OUT.mp4"; rm -f "$FIRST"
fi
ffmpeg -loglevel error -y -i "$D/$OUT.mp4" -frames:v 1 -q:v 4 "$D/$OUT-poster.jpg"
