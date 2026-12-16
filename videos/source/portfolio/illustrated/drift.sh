#!/bin/bash
# Usage: drift.sh STILL.png OUT_BASENAME [SECONDS]
# Free animation of a still: a slow circular camera drift plus a gentle breathing zoom.
# The path is one full period over the clip, so the last frame meets the first and the loop has no jump.
set -e
IN=$1; OUT=$2; T=${3:-12}; FPS=30; N=$((T*FPS)); D=$(dirname "$0")/../../../portfolio
ffmpeg -loglevel error -y -loop 1 -framerate $FPS -t $T -i "$IN" -filter_complex "\
[0]scale=3840:-1,zoompan=\
z='1.06+0.02*sin(2*PI*on/$N)':\
x='(iw-iw/zoom)/2*(1+0.6*cos(2*PI*on/$N))':\
y='(ih-ih/zoom)/2*(1+0.6*sin(2*PI*on/$N))':\
d=1:s=1280x720:fps=$FPS,format=yuv420p" -frames:v $N -an -c:v libx264 -crf 23 -preset slow -movflags +faststart "$D/$OUT.mp4"
ffmpeg -loglevel error -y -i "$D/$OUT.mp4" -frames:v 1 -q:v 4 "$D/$OUT-poster.jpg"
