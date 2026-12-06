# Animation lab (owner, Dec 5 2026): better motion, characters, sets, transitions; 5 style directions

## What the owner asked (answers, Dec 5 2026)
- Weak spots, ALL of them: stiff characters, faces & emotion, transitions, sets & depth; "make it more smooth".
- Characters: improve ALL of acting & motion, faces & lip-sync, detail & costume, crowds & creatures.
- Show **5 style directions** as **full reels** on **existing reels**, so the owner has real data to decide:
  1. **Painted-paper, polished** (our current look, richer light, texture, depth, smoother motion)
  2. **Indian miniature** (Pahari/Rajput feel: ornate borders, flat gold skies, detailed costume)
  3. **Comic-book ink** (bold outlines, strong colour, dramatic panels; original art, not a copy of any comic)
  4. **Cinematic 2.5D** (layered parallax, volumetric light, particles, deep camera moves)
  5. **Hand-painted anime-film look** (owner: "Ghibli style": lush painted skies and greenery, soft warm light, gentle motion;
     the feel only, never copying any studio's characters, designs or frames)
- Test reels (owner: "all of them"): **M04** (Draupadi, unposted, posts Dec 18), **M05** (Hanuman ji's flag, Dec 19),
  **P01** (Ketaki, Dec 16) and one **posted** Ramayana reel: **A07** (owner-approved format; pull its audio first:
  `python3 scripts/audiopack.py pull A07`).
- Approach: **both** a test lab (technique samples the owner picks from) **and** remakes of real reels compared side by side.
- Same voice and music in every version: **0 ElevenLabs credits**.

## Scope and order
4 reels × 5 looks = 20 full review cuts. Render **1080p review cuts only** (no 4K masters), ONE render at a time;
the winner later gets real masters. Send each direction as soon as it is ready, plus a side-by-side grid video per reel.

1. **Shared upgrades first (every look gets them):**
   - Smooth motion: idle breathing + weight shift + soft secondary motion (hair, sash, jewellery) inside `drawFigure`
     (`engine/art/rigs.js`); eased pose-to-pose acting (`lerpPose` keyframes per shot instead of single poses).
   - Acting library: walk, turn, kneel, bow, bless, embrace, point, strike, weep (pose presets + helpers).
   - Faces: bigger close-up framing option; lip-sync from the narration/character audio envelope (`timeline.json → shots[].env`
     already exists); blinks, brows and tears that change over a line.
   - Transitions: replace the dark soft cut (`main.js`, default branch of `FX_CUT`) with a library: match cut, light flash,
     whip pan, ink/paper wipe, dissolve through glow, and choose one per shot boundary (`script.json → shots[].in`).
   - Sets & depth: fog/mist layers, light shafts, drifting particles (dust, petals, embers), more parallax layers; vary sets.
   - Crowds & creatures: simple crowd fills (courtiers, soldiers), horses on the chariot, animals.
2. **The look system:** `LOOK=<name>` env (like PLATFORM) read in `main.js`; each look = finish preset (filter/edge/outline,
   palette grade, texture overlays, border frame) + figure drawing options (outline weight, shading style, eye style) +
   set palette. Presets in `engine/art/looks.js` so the template gets them too.
3. **Test lab sheet** (`reels/_lab`): each technique and each look on the same 3 frames; owner picks.
4. **Render** M04, M05, P01, A07 × 5 looks (`out/<ID>_LOOK_<name>.mp4`), grids, send.
5. Owner picks a direction → it becomes the default; M04/M05/P01 re-mastered if picked before their post dates
   (P01 Dec 16, M04 Dec 18, M05 Dec 19).

## Rules that still apply
Respectful names on cards; faces clear of text; figures above y≈1450 (captions); captions, bands and loop unchanged;
template_sync after engine changes; commit + push after every step; never post.

Start a fresh session with: **"animation lab: start"** (read this file first).

## Progress (session Dec 5 2026)
- DONE `engine/art/looks.js` (in the template too): `LOOK=paper|miniature|comic|cinema|anime` env. Each look = finish (SVG filters in
  `engine/js/index.html`: roughS = gentler boil, posterM = miniature flat colour, inkC = comic posterize + ink edges) + grade/light/bloom/
  particles/border overlays + figure outline + transition set. No LOOK = the classic finish, unchanged (posted/unposted reels render as before).
- DONE transitions (LOOK only): dissolve, glow, flash, whip, paper, ink, iris; first 0.5 s of each shot blends from the last frame of the
  previous one; `script.json → shots[].in` overrides ('cut' = none). Cuts per look: `LOOKS.<name>.cuts`.
- DONE figure life (LOOK only, `lifePose` in looks.js, called from `drawFigure`): breathing sway, weight shift, head + gaze drift,
  auto blinks (only when the shot left `eye` at 1), cloth/tail sway; `P({ still: true })` turns it off for a figure.
- DONE acting library in rigs.js: `ACT` presets (bow, namaste, bless, point, kneel, weep, embrace, strike, turn) + `act(keys, u)` tweens.
- DONE `scripts/look_lab.py <reel> classic,paper,...` → `out/<ID>_LOOK_<name>.mp4` (1080p, the reel's own mix) and `grid` → `<ID>_LOOK_GRID.mp4`.
- DONE review cuts + grids: M04, M05, P01, A07 × classic + 5 looks (out/<ID>_LOOK_*.mp4, sent to the owner Dec 5). WAITING: owner picks a look.
- TODO: lip-sync is per reel already (`mouthEnv`); bigger close-ups, crowds/creatures and per-reel acting need shots.js work on the
  winning look; miniature has no true flat gold sky yet (needs set-level sky colours).

## Flow 3D test: M04 (session Dec 5 2026)
AI video (Google Flow, 3D CGI style) under our own UI layer. Pack: `reels/M04/flow/FLOW_PACK.md`; edit list `reels/M04/flow/edl.json`.
- Output: `out/M04_LOOK_flow3d.mp4` (Instagram), `out/M04_LOOK_flow3d_youtube.mp4`, `out/M04_LOOK_side_by_side.mp4` (vs classic).
  1080x1920, 24 fps, 54.17 s, the reel's recorded `mix_short*.wav` (nothing re-recorded). Sent to the owner; WAITING: owner verdict.
- Method: `REEL=<reel> TIMELINE=timeline_short.json PLATFORM=… node studio/engine/js/render.js overlay 0 <frames> overlay.mov` renders only
  the UI (hook card, captions, verse band, logo, CTA, loop hook fade) on a transparent canvas (PNG-in-MOV, alpha); `scripts/clip_cut.py <reel>`
  cuts the clips per `flow/edl.json` (2–5 cuts per shot, a new picture every 2–3 s, alternating 6 % push-in / pull-out, 2x supersampled
  zoompan so it doesn't jitter), dissolves the last 1 s into the opening frame (loop), overlays the UI and muxes the mix.
- Flow setup: new project, Veo 3.1 Fast, 9:16, Ingredients to Video, "Return silent videos" on, x2 takes per prompt.
  Ingredient images (Nano Banana, 0 credits): Draupadi + Lord Krishna (match `character_looks`), Dushasana. Owner picked option 1/1/2.
- Credits: 18,734 → 18,584 = **150 credits** for 8 kept clips (~19 per kept clip; a Fast video = 10 credits per take, refused
  prompts are refunded). 720p downloads (free); the 1080p upscale is slow and was skipped; 4K costs 50.
- What worked: the STYLE line + Ingredients keep Draupadi and Lord Krishna on-model across clips; Draupadi stayed fully covered in every
  take; slow push-ins and close-ups (tear, sweating face) cut well at 2–3 s; Krishna's two terrace takes alternate well on the long shot 6.
- Problems + fixes:
  - Any prompt with the Dushasana ingredient was refused ("might violate our policies about generating prominent people"). Fix: drop that
    ingredient, describe him in text ("a proud fictional prince with a thin moustache, small gold crown, gold armbands and a dark green
    dhoti"); C4/C5/C6 then passed and he stays consistent (green dhoti) across them.
  - C8 (Krishna hears the cry) needed a rephrase: a golden thread of light travels from Draupadi to Lord Krishna; 1 of 2 takes came back.
  - Some takes came back letterboxed inside 9:16 (C3, C6): `cropdetect` every clip, set `crop` per clip in the edl.
  - Two takes stuck at 99 % and vanished on reload: regenerate. Download with real clicks (Download batch = zip of both takes);
    Chrome asks once to allow multiple downloads.
  - C4 has a glow bubble in its last ~2 s: avoid in the edl. One C2 take showed a figure that isn't the blue Krishna: rejected.
- Known nits: the hook card sits over Draupadi's hair/forehead ornament on frame 1 (eyes clear); during the last 1 s loop dissolve the
  FOLLOW/SUBSCRIBE button lies over her lower face (same placement as the classic loop).
- Clips/takes/sheets are not in git (`.gitignore`: `studio/**/flow/{clips,takes,sheets}/`); they are on the Mac that made them.

### Flow v2: photoreal live-action epic look (M04, Dec 5 2026)
Owner, after v1: "more continuity and more real or better looking; use the classic TV Mahabharata as reference". Costume and set style
borrowed only (silk, gold crowns, lamplit court, painted-epic palace); no real actor's face. Edit list `reels/M04/flow/edl_v2.json`.
- Output: `out/M04_LOOK_flow3d_v2.mp4`, `out/M04_LOOK_flow3d_v2_youtube.mp4`, `out/M04_LOOK_v1_vs_v2.mp4` (side by side).
- Model: Veo 3.1 Quality, 8 s, x2 takes. **Quality takes no image ingredients** ("You cannot use image ingredients with this model"), so:
  1. Look stills first (Nano Banana, 0 credits): 2–3 options per character, owner picks (Draupadi A1, Lord Krishna deep blue option 2).
     Rename the picked tiles "ING <name>" so the ingredient picker search finds them.
  2. One KEYFRAME still per clip in Image mode with the ING references (same hall, same costumes) = continuity lives in the keyframes.
  3. Video → Frames, Start frame = the keyframe (right-click tile → Add to prompt). C8 uses Start + End (Draupadi praying → Lord Krishna's
     hand on heart; a 2nd "Add to prompt" fills End) for a one-shot thread flight from the hall to Dwarka.
  The prompt only describes MOTION + camera ("Photorealistic live-action cinematic shot, natural motion, 35mm film look, … no text").
- Credits: 18,584 → 16,984 = **1,600** (100 per take, 16 takes, all kept as options). ~10x v1 per clip.
- Grid tip: every submission puts 2 new tiles in front, so a keyframe moves +2; submitting keyframes in reverse grid order keeps the next
  one on the same tile. Download per tile: right-click → Download → 720p (scripted with a menuitem click).
- Picks: C1 t2 (t1 drifts to a checker floor), C2 t1 (silk cascade), C3 t1 (t2 throws a die into the lens), C4 t1, C5 t1, C6 t1,
  C7 t1 + t2 as C7b cutaways, C8 t1 (t2 thread looks like lightning). Draupadi fully covered in every take; no letterboxing.
- Clips/takes/sheets are not in git (`flow/{clips_v2,takes_v2,sheets}/`); keyframes + look options are in `flow/options_v2/`.

### Flow v3: every clip matches its line, budget ≤ 200 credits (owner, Dec 5 2026)
Owner on v2: "too expensive, max budget ~200 credits" and "you say vastra haran and that guy is not even taking Draupadi's vastra".
- Audit (1 fps sheet next to the captions) found 3 wrong pictures + 1 missing one, all now fixed: "dragged her into the hall" showed
  them standing calmly; "pull at her garment" showed him pulling a separate cloth off the floor; "another garment appeared" showed only
  a floor heap; "Draupadi cried Govinda" showed only Krishna. Table: `reels/M04/flow/SHOTPLAN.md`. Edit list `flow/edl_v3.json`.
- RULE: write the shot plan first (caption phrase + time → who does what to whom), build the keyframe so the action is IN the still
  (e.g. the silk visibly runs from HER sari into his fists), then animate. Check the cut against the plan again.
- Prices per 8 s take (Dec 5): Veo 3.1 Lite **5**, Fast 10, Quality 100, Omni 1.2 Flash 24 (checked earlier); Fast/Quality/Omni 1.1 leave Dec 7.
  Lite from a good keyframe looked as real as Quality here. Budget for a SHORT40 reel: ~10 clips × 2 takes on Lite ≈ 100 credits,
  keyframes 0 credits, room for retakes inside 200.
- Fix cost: 20 credits (DRAG + PULL, 2 Lite takes each); Lite renders in ~1 min. Rejected: PULL take 1 (silk turns into a floating blob).

## LOOK=smooth: the classic look, smoother motion only (owner, Dec 6 2026: "keep the theme as in our main release, slightly improve animations")
- Owner asked to push it further three times: v1 → v4 (`engine/art/looks.js → LOOKS.smooth`). Classic gouache finish, colours, grain unchanged.
  v1 figure life + soft dissolves; v2 boil on sixes, stronger life, eased gaze, camera beats eased over 1 s, 0.7 s dissolves, dust motes;
  v3 pose springs (follow-through), handheld float, boil on eights, faint warm light; v4 2.5D layer parallax (`withCam`), talking gestures, low mist.
- Review cuts: `reels/M05/out/M05_classic_vs_smooth_v{2,3,4}.mp4` (sent). Frame jitter vs classic: v2 −22 %, v3 −27 %.
- Owner said "not yet" (Dec 6), then **"make v4 default" (Dec 6)**: no LOOK = smooth v4; `LOOK=classic` renders the old way.
  On branch `claude/m04-flow3d-test` (not merged, not template-synced: owner approves every sync to main). Already-uploaded reels keep their files
  until re-rendered.

### v5: "do all" (owner, Dec 6 2026), 11 upgrades on top of v4
Engine (every reel, `LK` flags in `LOOKS.smooth`):
1 `lipsync` mouths follow the voice envelope (`mouthEnv`) while a figure speaks. 2 `listen` listeners turn to the speaker, small nods, soft smile.
3 `dof` far layers soften by depth (`dofAmount`, cached blurred copy), more in close-ups and reveals. 4 `wind` one shared gust (`WIND`/`WINDX`)
moves pleats, tails, mist, particles together. 5 `glint` crown/jewel star glints every 3–5 s; `flicker` firelight on rim + warm light in palace/court/
battle sets (`FIRE_SCENES`). 6 `scene` particles by set kind (`SCENE_FX`: embers, fireflies, snow, petals, dust; sets tagged by `tagSets()`).
7 `mblur` speed blur on fast camera or limb moves (`speedBlur`, same shot only). 8 `smartCuts` CTA dissolve, reveal glow, action words whip.
Per reel (written in `shots.js`, shown on M05 only): 9 acting by `act()` beats (Bhima walks in, bows, namaste; Hanuman blesses, roars with a fist),
10 face close-ups (camera pushes to the face on the key line, faces kept above y≈1450 clear of cards), 11 story-timed camera (moves start on
`sentenceStarts`). Other reels get 9–11 only when their shots are reworked. Review: `reels/M05/out/M05_classic_vs_smooth_v5.mp4`.

### v6: "do all 14" (owner, Dec 6 2026), on top of v5
Engine (`LOOKS.smooth` flags; `LOOK=classic` untouched):
1 `props` mace (`CH.*.mace`: Bhima, Hanuman ji in the Mahabharata cast) carried in the near hand over the shoulder, set down at the side
when the hands are busy; Lord Krishna's flute in the sash (`ch.flute`). A pose can hide it (`mace: 0`). 2 `hands` finger poses (`drawHandFine`).
3 `contact` foot shadows, a dust puff + footstep event on each step, grass at the feet in forest / hermitage sets. 4 `emote` faces follow the
sentence's narration tag (`EMO_TAG` → `EMO`), full on a speaker, half on the others. 5 `gait` hips dip and rise, lean, fuller arm swing (`gaitPose`).
6 `live` birds cross the sky, the sky layer drifts, forest trees sway (layer skew), chariot flags flutter. 7 `secondary` a swing per figure
(speed + breeze) moves garlands, earrings and a trailing scarf (`ribbon`, crowned men). 8 `mood` grade per tag (`MOOD`), the light leak
comes from the rim-light side, god rays on reveals / `post.divine`. 9 `divine` `divineAura()`, blessing sparkles from a `bless` hand (ACT.bless).
10 `matchCuts` a soft cut between shots in the same set becomes a zoom-through on the main face. 11 `autoAct` + `storyCam` a beat (nod + hand)
on each new sentence; SHORT40 camera beats on sentence starts (≤ 2.6 s apart); the sentence that names a figure on screen (or a reveal's last)
pushes in to that face. Shots that move their own camera set `post.ownCam` (beats only). 13 `hookMotion` the first second pushes out with a
light sweep; the loop ends on that framing. 12 `sfx` events (`ev()`, `sfxAt(at, 'roar')`) → `scripts/foley.py` (synthesised ambience per set +
steps, whooshes, shimmer, wings, roar; ducked under the voice; −14 LUFS). 14 `qa` telemetry → `scripts/reel_qa.py` (faces under caption / band /
hook card, frozen stretches, jitter, edge gaps, loudness → `out/<ID>_QA.md`). `look_lab.py` runs foley + QA for v6 cuts.
Not done: water ripples (sets don't mark water). Foley is in the review cuts only; masters (`masters.py`) still use the plain mix.

### v7: VFX, "all" then "keep all" (owner, Dec 6 2026), on top of v6
Engine (`LOOKS.smooth.vfx` switches; `LOOK=classic` untouched). Light: `rays` shafts zoom-blurred out from the frame's brightest spot
(`brightSpot`, 5x5 smoothed so a glint can't win; strength per set `RAY_SETS`), `bloom` 0.14, `flare` soft sun glare in open-sky sets
(`FLARE_SETS`, kept low), `figLight` key light wraps onto the lit side, `longShadow` a figure's silhouette laid on the ground in low-sun sets
(`SHADOW_SETS`; not for seated figures or `light.long: 0`, e.g. Arjuna standing on the chariot). Depth: `haze` far layers take the air's
colour (`HAZE_SETS`, cached `hazedLayer`), `occlude` soft dark leaves / a curtain / a trunk by the lens, moving 2.4x the camera (not on the
hook shot; top-right, the logo is top-left). Elements: `smoke` off every `flame()` and `fire()`, `waterReflect(c, wy, t)` + `ripples()`,
`weather` falling leaves in forests, `post.weather = 'rain' | 'storm'` (rain, splashes, darker grade, lightning + a `thunder` event).
Impact: `post.shake` (camera), `post.shock = { x, y, k }` (a ring that bends the picture). Helpers for shots: `arrowTrail`, `sparks`,
`dustBurst`, `cosmos`, `halo`, `glowTrail`. Cuts: `paint` a watercolour bleed when the set changes. Sound: foley adds the paint swell + thunder.
**Characters keep their colour** (owner: "too much flares making the main characters lose the real vibrant colour"): every figure is stamped
into `FIG_MASK`; the finish takes a clean copy before bloom / shafts / glare / light leak and puts 85% of it back on the characters (`keepFig`).
Test scene for what M05 doesn't use: `reels/_vfxlab` (not a reel). Review: `reels/M05/out/M05_v6_vs_vfx_v7b.mp4` (QA PASS).
Masters (Dec 6 2026): `make_reel.py master` now merges the chunks' events and mixes the picture's sounds into both masters (`foley.py`;
`FOLEY=0` to skip); events kept as `out/<ID>_SHORT.events.json` for `reel_qa.py`. M05 is the first reel with v7: finals, cover and
masters uploaded for review (Dec 6 2026). Next (owner): bring the other unreleased reels to this style, one at a time.

### Restyle of the unreleased reels to M05's look (Dec 6 2026)
M07–M10: the AI-video cut dropped; new painted `shots.js` on the same script, timing and recorded audio (pull with `audiopack.py pull <ID>`).
D01, M02, M03, P01, A08, A15, A17, A18, A38, A62, M04 were already painted: added beats (push-ins on the line that names a face, `act()`
gestures, `post.divine` / `shake` / `shock` on reveals, `sfxAt` foley); A104 is derived from LF01 and gets v7 from the engine alone.
Lessons: there is no `whoosh` foley type (use `sfxAt(t, 'cut', { cut: 'whip' })`); a reel helper must not reuse an engine name (M04's
`ribbon()` hid the rig's `ribbon()` and crashed every figure: renamed `sariRibbon`); draw held props at the figure's returned `handN`;
clip waist-deep figures at the waterline (`inPool`); a push-in can drop a face under the captions, so check stills at each push's end.
Covers: re-pick `thumbnail.frame/zoom/focus/art_shift` on the new art (`make_reel.py thumb <reel> 2s,5s,...` → candidates); faces sit
between the stamp (~y 750) and the payoff line (~y 1380). Pipeline per reel: `make_reel.master(reel, short=True)` → `reel_qa.py` → sheet,
desk → `media.py` preview / thumbnail / citations / caption → `masters.py <ID> --short` → `status.py done <ID>`.
