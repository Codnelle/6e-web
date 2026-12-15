#!/bin/bash
# usage: edit.sh DIR N L X  (DIR holds s1.mp4..sN.mp4; L = seconds used per shot; X = crossfade) -> DIR/hero.mp4
set -e
D=$1; N=${2:-4}; L=${3:-6.5}; X=${4:-1.0}
ins=""; pre=""; order=($(seq 1 $N) 1)
for i in "${!order[@]}"; do n=${order[$i]}; ins="$ins -i $D/s$n.mp4"
  pre="$pre[$i:v]trim=0:$L,setpts=PTS-STARTPTS,fps=25,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1,format=yuv420p[v$i];"; done
chain=""; last="v0"
for k in $(seq 1 $N); do off=$(python3 -c "print(round($k*($L-$X),3))"); chain="$chain[$last][v$k]xfade=transition=fade:duration=$X:offset=$off[x$k];"; last="x$k"; done
END=$(python3 -c "print(round($N*($L-$X)+$X,3))")
# grade: natural and warm, slightly calmer and darker so the headline reads
grade="trim=$X:$END,setpts=PTS-STARTPTS,eq=saturation=0.9:contrast=0.97:brightness=-0.04"
ffmpeg -loglevel error -y $ins -filter_complex "$pre$chain[$last]$grade[out]" -map "[out]" -an -c:v libx264 -preset slow -crf 25 -maxrate 3.4M -bufsize 6.8M -pix_fmt yuv420p -profile:v high -movflags +faststart $D/hero.mp4
ffmpeg -loglevel error -y -ss 0.5 -i $D/hero.mp4 -frames:v 1 -q:v 3 $D/hero-poster.jpg
ffprobe -v error -show_entries format=duration,size -of compact $D/hero.mp4
