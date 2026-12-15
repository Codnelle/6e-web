# Hero video source

`videos/hero.mp4` tells the UNiLENZ story in 6 shots: the locations you run, the equipment in them, the sensors watching it, and the 24x7 command centre acting on it. The shots were generated with Higgsfield (Cinema Studio Video 3.0, 1080p, 5 s each, no audio) and cut together by `edit.sh`:

1. Bank branch with an ATM at dusk (job 00e27785-0193-493d-8290-fea89b98a914). The first 1.4 s are cut off because they show a logo-like sign.
2. Data centre aisle of server racks (job 4466f77d-034b-4f36-a668-a85c1e19e316)
3. Telecom tower site with shelter, generator and batteries (job b1f9a704-fab7-46b4-80a2-c0f5a7c1845a)
4. Office rooftop HVAC, chillers and solar (job 65beb4bc-8fb2-4358-bc35-962e055fb924)
5. IoT gateway and energy meter in an electrical panel, green status light (job c0f207ce-a417-4ba9-934b-c911e9886026)
6. 24x7 command centre with a wall of site dashboards (job b4c15702-df47-4da6-9882-72101077aadd)

An earlier take of shot 6 (job dfa40840-08a3-4a5a-be45-8c08ebee9e84) was not used: its AI-drawn map of India had inaccurate borders. Don't use AI-generated maps of India.

The final video is a 16.8 s seamless loop at 1920x1080, 25 fps, 5.9 MB: 3.6 s of each shot, 0.8 s crossfades, a slightly darker natural grade so the headline reads, no audio, and the end fading back into the start. `videos/hero-poster.jpg` is the still shown before the video loads. Earlier versions are in the Higgsfield workspace history.

To re-cut: download the 6 clips as `s1.mp4` … `s6.mp4` into a folder (trim the first 1.4 s off shot 1), then run `./edit.sh FOLDER 6 3.6 0.8`.
