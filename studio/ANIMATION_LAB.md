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
