set -e
G="eq=saturation=0.7:contrast=1.12:brightness=-0.04,colorbalance=rs=-0.06:gs=-0.02:bs=0.10:rm=-0.05:bm=0.06,vignette=PI/5"
S="scale=960:540:force_original_aspect_ratio=increase,crop=960:540,fps=25"
mk(){ # name src start len
  n=$1; s=$2; st=$3; L=$4; E=$(python3 -c "print($L-1)")
  ffmpeg -v error -y -ss $st -t $L -i $s -ss $st -t 1 -i $s -filter_complex \
   "[0:v]$S,trim=1:$L,setpts=PTS-STARTPTS[a];[1:v]$S,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=1:offset=$(python3 -c "print($L-2)"),$G,format=yuv420p[v]" \
   -map "[v]" -an -c:v libx264 -preset slow -crf 27 -movflags +faststart out/$n.mp4
}
mk banking orig/bank.mp4 2 11
mk buildings orig/buildings.mp4 0 11
mk retail orig/retail.mp4 0 9
mk telecom orig/telecom.mp4 2 11
# data centres: slow push-in on licensed photo, ping-pong so it never jumps
ffmpeg -v error -y -loop 1 -t 10 -i /home/user/6e-web-repo/videos/source/portfolio/v7/orig/03-data.jpg -filter_complex \
 "scale=1920:-2,crop=1920:1080,zoompan=z='1.0+0.08*(0.5-0.5*cos(2*PI*on/250))':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=960x540:fps=25,trim=0:10,$G,format=yuv420p[v]" \
 -map "[v]" -an -c:v libx264 -preset slow -crf 25 -movflags +faststart out/datacentres.mp4
