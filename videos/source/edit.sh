#!/bin/bash
# usage: edit.sh DIR  (DIR holds s1.mp4..s5.mp4) -> DIR/hero.mp4, DIR/hero-poster.jpg
set -e
D=$1; L=4.4; X=0.8
ins=""; pre=""
order=(1 2 3 4 5 1)
for i in "${!order[@]}"; do n=${order[$i]}; ins="$ins -i $D/s$n.mp4"
  pre="$pre[$i:v]trim=0:$L,setpts=PTS-STARTPTS,fps=25,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1,format=yuv420p[v$i];"; done
chain=""; last="v0"
for k in 1 2 3 4 5; do off=$(python3 -c "print(round($k*($L-$X),3))"); chain="$chain[$last][v$k]xfade=transition=fade:duration=$X:offset=$off[x$k];"; last="x$k"; done
END=$(python3 -c "print(round(5*($L-$X)+$X,3))")
# grade: slightly cooler and calmer, a touch darker so the headline reads
grade="trim=$X:$END,setpts=PTS-STARTPTS,eq=saturation=0.88:contrast=1.04:brightness=-0.03,colorbalance=bs=0.05:bm=0.03:rh=-0.02"
ffmpeg -loglevel error -y $ins -filter_complex "$pre$chain[$last]$grade[out]" -map "[out]" -an -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -profile:v high -movflags +faststart $D/hero.mp4
ffmpeg -loglevel error -y -ss 0.5 -i $D/hero.mp4 -frames:v 1 -q:v 3 $D/hero-poster.jpg
ffprobe -v error -show_entries format=duration,size -of compact $D/hero.mp4
