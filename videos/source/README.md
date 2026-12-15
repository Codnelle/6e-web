# Hero video source

`videos/hero.mp4` is 4 shots generated with Higgsfield (Cinema Studio Video 3.0, 1080p, 7 s each, no audio), in the style of a calm corporate energy-company hero (wide, warm, slow aerial footage), then cut together by `edit.sh`:

1. Telecom tower in open fields at golden hour (job cf44681f-f663-4ed4-a774-8f79169aa260)
2. Solar farm at sunset (job 211909f4-a159-4662-b88c-39ac32178adc)
3. Data centre campus at dusk, lights coming on (job 0998b9d2-4926-4d39-ae92-bc8c42d3b9b0)
4. City skyline at blue hour (job e27e4aa9-df51-4478-8bfb-64cb08225897)

The prompts are in each job's details in the Higgsfield workspace history. The final video is a 22 s seamless loop at 1920x1080, 25 fps, 6.5 MB: 6.5 s of each shot, 1 s crossfades, a slightly darker natural grade so the headline reads, no audio, and the end fading back into the start. `videos/hero-poster.jpg` is the still shown before the video loads.

An earlier 5-shot version (city, data centre, telecom tower, solar farm, command centre) is also in the Higgsfield history.

To re-cut: download the 4 clips as `s1.mp4` … `s4.mp4` into a folder and run `./edit.sh FOLDER 4 6.5 1.0`.
