# Hero video source

`videos/hero.mp4` is 5 shots generated with Higgsfield (Cinema Studio Video 3.0, 1080p, 5 s each, no audio), using the prompts in `../HIGGSFIELD-PROMPTS.md`, then cut together by `edit.sh`:

1. City skyline at blue hour (job 085d1d37-fee0-4b74-99ca-b33ec0a4a1e9)
2. Data centre campus with rooftop cooling (job d9c4d819-f22c-425e-8044-53d1e194c0f0)
3. Telecom tower at sunset (job 19049a47-6d90-4ff0-a3f8-a1cb4c222e3f)
4. Solar farm at golden hour (job 7f6a51b7-a9d8-4acc-801e-455f73186f57)
5. 24x7 command centre (job ab0790bd-af4d-4717-9fc1-5ba9bb9fccab)

The clips are in the Higgsfield workspace's generation history. The final video is an 18 s seamless loop at 1920x1080, 25 fps, 7.4 MB, with 0.8 s crossfades, a light cool grade, no audio, and the end fading back into the start. `videos/hero-poster.jpg` is the still shown before the video loads.

To re-cut: download the 5 clips as `s1.mp4` … `s5.mp4` into a folder, run `./edit.sh FOLDER`, then compress:

```bash
ffmpeg -i FOLDER/hero.mp4 -c:v libx264 -preset slow -crf 25 -maxrate 3.4M -bufsize 6.8M -pix_fmt yuv420p -movflags +faststart -an hero.mp4
```

To change a shot, regenerate it in Higgsfield with its prompt, replace that clip and re-run.
