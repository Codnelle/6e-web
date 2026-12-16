# Portfolio tour clips

Six clips for the homepage "Portfolio tour" section (`videos/portfolio/`).

- Product reference: `ref-deck-devices.png`, cropped from page 3 of the 6E introduction deck v23.0. The devices follow the deck's images, not photos of the real hardware.
- Stills: `NN-*-start.png` / `NN-*-end.png` (Higgsfield gpt_image_2_6), storyboard in `storyboard.jpg`.
- Clips: Higgsfield cinematic_studio_3_0, 5 s, 720p, start + end frame. Raw output in `raw/`.
- Web encode: `encode.sh RAW OUT [pingpong|dissolve]`. 01 uses pingpong (camera move only); 02–06 use dissolve so people never move backwards.

| # | Start still | End still | Video job |
|---|---|---|---|
| 01 Devices | 9fbd44bf-e091-45e7-8f1f-64b1eb72ce2b | 5a266b84-0d66-4a69-aa20-56c1612ec231 | 6782b59e-594f-4216-be05-e34eca841210 |
| 02 Edge | 88eae4e2-5c7b-4b69-af5d-727324f9b93d | 9a684b3b-9a1e-465f-88d8-91aa17ce2a46 | 1709ad2a-df40-427a-a875-f4558016bd5d |
| 03 Data | 72da451c-da76-47ba-a74a-b9bc7e8d2736 | bd7723bf-4a9d-4ed5-92b7-9152796cd798 | f5ece88d-619d-4cf4-86da-5857166baba9 |
| 04 Tryxi | 5758b5ed-c96d-44a9-bb1c-1cf2cbd3dd43 | 031676e1-9042-4ad0-afe2-02cac9f5bdbc | b981e41a-0d50-4997-9eb7-579b7f2ed16b |
| 05 Apps | 0e4a1f3b-3d5f-4401-82b3-a497e822d9db | 01995bc7-368c-4f7c-8e8e-c3673e1793ea | 035ad9cd-7fba-4184-a3d0-846da4966b11 |
| 06 People | dd5cc54d-9f68-4f0a-b6c0-007f6285967a | 474f5840-7316-41f9-919a-6715dcb94156 | 0fee761e-d887-4ab2-aad8-5cad56b95251 |

## Current version: illustrated, product only (live)

The live-action clips above were replaced. The tour now uses five product-only illustrated stills in `illustrated/`, animated for free on this machine with `illustrated/drift.sh STILL OUT [SECONDS]`: a 12 s slow circular camera drift with a gentle breathing zoom. The path is one full cycle, so the last frame meets the first and there is no visible loop point. No Higgsfield video credits used.

| # | Still | Higgsfield image job |
|---|---|---|
| 01 Devices | illustrated/01-devices.png | a9588b98-7910-4bc3-8804-cae6181056d9 |
| 02 SCALE X | illustrated/02-edge.png | cb6e6b29-7d03-462e-96c0-b2b11e710555 |
| 03 ScaleData | illustrated/03-data.png | 9ff14094-539d-4dbb-b808-8eeb7154cd49 |
| 04 Applications | illustrated/04-apps.png | 3c969815-74c6-4add-ac2d-8d305711cd70 |
| 05 Command centre | illustrated/05-command.png | 3d2c403b-7b1d-43ac-8025-d48dc62c8f01 |

01 Devices now uses a real Higgsfield animation (cinematic_studio_3_0, 5 s, 720p, same still as start and end frame, job 1deb7974-b060-492e-902a-f17d8c9c1d11), raw in `illustrated/01-devices-motion-raw.mp4`. Clips 02–05 still use the free drift.

## Current version (live): Devices video + Magnific stills

- 01 Devices: Magnific still (`magnific/01-devices.jpg`). The Higgsfield motion clip is kept in `illustrated/01-devices-motion-raw.mp4` but no longer used.
- 02–05: still images made in Magnific (free plan), shown as plain images in the tour. Sources in `magnific/`; 02 and 03 were remade from the earlier illustrated stills so the products match the deck (`02-edge-v2.jpg`, `03-data-v2.jpg`). The first 02/03 attempts (`02-edge.jpg`, `03-data.jpg`) had the wrong products and are not used.

## v3 (live): Magnific, one subject per frame on plain navy
Folder `v3/`. Live files come from: 01-devices.jpg, 02-edge.jpg, 03-data-b.png, 04-apps.png, 05-command-b.png
Steps 03, 04 and 05 replaced in v4: `v4/data.html`, `v4/apps.html`, `v4/people.html` rendered with Playwright at 2x, downsized to 1600x900 (`v4/*.jpg`), linked `?v=4`. Figures and names in them are illustrative examples.
(resized, JPEG q82, into `videos/portfolio/`, linked with `?v=3`). `01-devices-b.jpg`, `03-data.png`, `05-command.png` are unused retries/firsts.
References: `ref-deck-devices.png` (Devices), `magnific/02-edge-v2.jpg` (Edge).

## v5 (live): one coded set for all five steps
Folder `v5/`: `base.css` (shared window, tabs, colours), `parts/NN-*.html` (each screen's content), `build.py` (wraps parts in the shared
window and renders 1600x900 JPGs; run `SHOT=path/to/shot.js python3 build.py`, shot.js = Playwright screenshot at 2x).
All five follow one example incident at Site 087 (Rack B4 inlet temp). Figures, names and times are illustrative, not real data.

## v7 candidate: licensed real photography (Freepik stock via Magnific), one shared grade
`v7/orig/` = downloads, `v7/grade.py` = 16:9 crop + navy grade + vignette, `v7/*.jpg` = graded 1600x900.
Stock IDs: 01 181479700 (electrical panel), 02 5265554 (network switch, fibre), 03 31177856 (data-centre corridor),
04 418944443 (tablet in facility), 05 418614010 (operator at monitors). Free-licence items: check Freepik attribution terms before launch.
