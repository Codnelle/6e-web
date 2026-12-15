# Hero video: Higgsfield shot prompts

The goal is a 20-second background loop in the style of a corporate energy-company hero: slow, cinematic drone footage at dusk, made up of five shots cut together, with no text or logos. The site dims and tints it navy, so shots should be rich but not busy.

**Model:** use **Cinema Studio Video 3.0** (`cinematic_studio_3_0`), Higgsfield's cinema-grade model: 16:9, 1080p, 5 s, genre `auto`, audio off. A cheaper alternative is **Seedance 2.5** (`seedance_2_5`): mode `t2v`, 16:9, 1080p, 5 s, `generate_audio` off. To keep credit use low, make 480p drafts first and finalize only the ones you like.

**Settings for every shot:** 16:9, 1080p or higher, 5 seconds, no audio. Use the slowest camera motion available. A drone or aerial preset suits shots 1–4; use a slow dolly-in for shot 5.

**Add to the end of every prompt:**
> Photorealistic, shot on a cinema drone camera, natural light, shallow haze, subtle film grain, professional corporate documentary look, smooth slow motion, no text, no logos, no signage, no watermarks.

## Shot 1: City at dusk (opening)
> Slow aerial drone shot gliding forward over a modern Indian city skyline at blue hour, glass office towers and commercial buildings with warm lit windows, streets glowing below, deep navy sky with a faint orange band on the horizon, calm and expansive.

## Shot 2: Data centre
> Slow aerial drone shot moving sideways over a large modern data centre campus at dusk, rows of rooftop cooling units and chillers, clean industrial architecture, soft blue and white lights along the building edges, backup generator yard beside it, quiet and precise.

## Shot 3: Telecom tower
> Slow drone shot rising alongside a tall steel lattice telecom tower at sunset in open Indian countryside, antenna panels and microwave dishes in silhouette, red aviation light blinking at the top, warm golden sky, long shadows on the ground.

## Shot 4: Solar and energy
> Slow aerial drone shot gliding over a large solar farm at golden hour, long rows of photovoltaic panels reflecting the warm sky, a small substation and battery storage containers at the edge, distant hills in haze.

## Shot 5: Command centre (closing)
> Slow dolly-in through a modern 24x7 network operations command centre at night, large video wall of dashboards and site maps glowing blue and green, operators at desks seen from behind and out of focus, dim ambient lighting, calm and focused atmosphere.

## Optional extra shots

**6: Bank branch street**
> Slow drone shot drifting along a busy Indian city street at night, a row of bank branches and retail stores with lit fronts, ATM kiosks glowing, light traffic trails, no readable signs.

**7: Retail and buildings**
> Slow aerial shot over a large shopping mall and office park at dusk, rooftop HVAC units in neat rows, parking lot lights coming on.

## Edit plan (done here once the clips are uploaded)

1. Order the clips 1 → 2 → 3 → 4 → 5, trimmed to about 4 s each, with 0.8 s crossfades, about 20 s in total.
2. Grade them for one consistent look: cooler shadows, a slight navy tint and brand-green highlights where they suit, toned down so the headline stays readable.
3. Make the loop seamless by fading the end of shot 5 into the start of shot 1.
4. Export `videos/hero.mp4`: 1920x1080, H.264, no audio, under about 8 MB. Also save a poster image.

**Note:** the prompts avoid real company names, logos and readable signs, so the footage can't be mistaken for a specific real building or brand.
