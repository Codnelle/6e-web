#!/bin/bash
# Vista-style cut: short shots (L s each) joined by quick dissolves (X s), seamless loop.
# usage: edit-vista.sh DIR L X clip1 clip2 ...  (clip = file in DIR; suffix :lb crops letterbox bars) -> DIR/hero.mp4
set -e
D=$1; L=$2; X=$3; shift 3; clips=("$@" "$1"); N=$#
ins=""; pre=""
for i in "${!clips[@]}"; do c=${clips[$i]}; f=${c%%:*}; crop=""
  [[ $c == *:lb ]] && crop="crop=iw:ih*0.91,"
  ins="$ins -i $D/$f"
  pre="$pre[$i:v]trim=0.3:$(python3 -c "print(0.3+$L)"),setpts=PTS-STARTPTS,fps=25,${crop}scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,setsar=1,format=yuv420p[v$i];"; done
chain=""; last="v0"
for k in $(seq 1 $N); do off=$(python3 -c "print(round($k*($L-$X),3))"); chain="$chain[$last][v$k]xfade=transition=fade:duration=$X:offset=$off[x$k];"; last="x$k"; done
END=$(python3 -c "print(round($N*($L-$X)+$X,3))")
grade="trim=$X:$END,setpts=PTS-STARTPTS,eq=saturation=0.95:contrast=1.0:brightness=-0.04"
ffmpeg -loglevel error -y $ins -filter_complex "$pre$chain[$last]$grade[out]" -map "[out]" -an -c:v libx264 -preset slow -crf 25 -maxrate 3.4M -bufsize 6.8M -pix_fmt yuv420p -profile:v high -movflags +faststart $D/hero.mp4
ffmpeg -loglevel error -y -ss 0.5 -i $D/hero.mp4 -frames:v 1 -q:v 3 $D/hero-poster.jpg
ffprobe -v error -show_entries format=duration,size -of compact $D/hero.mp4
