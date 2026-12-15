# Hero video source

`hero.mp4` is an original animation drawn in `hero-city.html`: a city at blue hour with office towers, data centres with rooftop cooling units, solar roofs and telecom towers with blinking aviation lights. Mint-green status lights pulse on rooftops, as if each site is connected and watched 24x7. The camera drifts slowly. It's a 12 s seamless loop at 1920x1080, 25 fps, with no audio.

To re-render after changing the scene (needs Node with Playwright, and ffmpeg). The first command renders 14 s of frames; the second blends the last 2 s into the start so the loop has no jump:

```bash
node render.js full frames 14
ffmpeg -framerate 25 -i frames/f%04d.jpg -filter_complex "[0]split[a][b];[a]trim=start_frame=0:end_frame=300,setpts=PTS-STARTPTS[main];[b]trim=start_frame=300:end_frame=350,setpts=PTS-STARTPTS[tail];[main]split[m1][m2];[m1]trim=start_frame=0:end_frame=50,setpts=PTS-STARTPTS[head];[m2]trim=start_frame=50,setpts=PTS-STARTPTS[rest];[tail][head]blend=all_expr='A*(1-N/50)+B*(N/50)'[x];[x][rest]concat=n=2:v=1[v]" -map "[v]" -c:v libx264 -preset slow -crf 21 -pix_fmt yuv420p -movflags +faststart -an ../hero.mp4
```

To preview one still at a given second: `node render.js preview prev 4`.
