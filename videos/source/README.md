> **Live now:** the 6-shot portfolio cut (restored from commit 9cf8fb8). The Vista-style and night-shift cuts below were rejected; kept for reference only.

# Hero film: Vista-style location film (current)

Modelled on the vistaenergy.com hero (15 s loop, ~2.5 s shots, wide aerials, one anonymous hard-hat hero, golden/blue hour).
Cut: `./edit-vista.sh DIR 2.8 0.5 c1.mp4 c2.mp4 c6.mp4 c7.mp4 c3.mp4 c4.mp4 c5.mp4` (16.1 s loop).
Keyframes: GPT Image 2.6. Motion: Cinematic Studio 3.0, 1080p, keyframe as start image.

| Order | Clip | Shot | Keyframe job | Video job |
|---|---|------|--------------|-----------|
| 1 | c1 | Dawn, misty Western Ghats, tower on ridge | 3e558f2a-5a7d-41ee-8764-859a536184c3 | bb88c44b-8034-425a-a6af-78ff57953926 |
| 2 | c2 | Sunrise, tower in paddy fields | cff42b5b-866f-4e76-bd73-af4f0d12d871 | 828d0da6-8f6e-47dd-ac8f-537421ff61d5 |
| 3 | c6 | Hard-hat technician silhouette facing the tower | e0a6fb1b-6b23-4a49-8c10-6f9058623e72 | d917eb22-0b35-4e45-af6d-b39a92d68272 |
| 4 | c7 | Aerial: crew + pickup working at tower site | 3265e6d2-1b3f-4f09-898f-9a047d983ea1 | debf362d-a6d9-458a-939f-89ad5fa4dc15 |
| 5 | c3 | Sunrise glide over city rooftops (HVAC, solar) | a71e4455-e603-483e-984b-c0cd9e48774e | 54b4eea1-a020-4cd3-8fb5-0513755a2c9d |
| 6 | c4 | Dusk street with bank branch / ATM | 03557f31-10b3-4535-8f22-50571cb46aa9 | 9e0090c9-ceaa-4d9e-ab40-30da9bc24584 |
| 7 | c5 | Blue hour, data centre campus | f033bf86-ed6d-41b8-9c78-58bd7a25996a | 8ba1bda6-5431-40e8-b3e7-fca49ff73b38 |

---

## Earlier cut (documentary night-shift film, replaced)

### "Someone's always watching"

One night in 6E's world, shot like a documentary (35mm look, handheld, practical light). Cut: `./edit.sh . 6 4.4 0.8` (21.6 s loop).

Cast portraits (Soul 2): operator 33c7ed08-2bea-44bc-8960-aff12e62ac69, technician 160a9221-964e-4207-b21d-dabda003c8a9.
Keyframes: GPT Image 2.6 with the portraits as references. Motion: Cinematic Studio 3.0, 5 s, 1080p, keyframe as start image.

| # | Shot | Keyframe job | Video job |
|---|------|--------------|-----------|
| 1 | Dusk: branch manager locks the bank door beside the ATM | 7b1de642-2f8c-44fa-81ed-2d8cb57ed7cb | fc451b78-bf79-4cea-b5cb-1dc77a2f80f3 |
| 2 | Night: operator spots an amber alert | 3732a356-57aa-4889-98ce-7d2e0d56c483 | 704d36ea-a437-4ecc-945e-2fc405aeda2f |
| 3 | She calls it in on her headset | 78b4af55-e397-4ed2-bb2e-63da5f57b969 | b67449e8-b496-4b82-9393-1ab6dee6ff5b |
| 4 | Technician walks to the tower-site cabinet | b9b6efbd-2290-4c7c-bdc7-59455dcd8014 | db2027b6-fee9-4a76-9db9-f731e345af96 |
| 5 | His hands fit the sensor, green light | 4cc23b14-7a2b-476e-b7e0-ec9082194759 | 3f67fb6b-c6b8-420d-9fd2-16745c8b00cc |
| 6 | Morning: the branch opens, first customer | 519dab8a-0406-4439-9428-0a261187a328 | 148433ca-1306-436c-903f-d732a7aa939a |

Rules: no text, logos or readable signage; never use AI-drawn maps of India.

---

## Previous cut (6 portfolio shots, replaced)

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
