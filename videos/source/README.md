# Hero video source

`hero.mp4` is an original animation drawn in `hero-scene.html`: a night map of connected locations with data arcs between cities, and sites that flash amber for a fault and then go green when it is resolved. It's a 12 s seamless loop at 1920x1080 with no audio.

To re-render after changing the scene (needs Node with Playwright, and ffmpeg):

```bash
node render.js full frames
ffmpeg -framerate 30 -i frames/f%04d.png -c:v libx264 -preset slow -crf 22 -pix_fmt yuv420p -movflags +faststart -an ../hero.mp4
```
