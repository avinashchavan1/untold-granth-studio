# 3D character test (Blender): M11, one shot

Owner, Dec 16 2026: try the blender-skills pack (https://github.com/arjun988/blender-skills, MIT) to see if 3D
characters look better than our 2D canvas art. Video only (keep M11's recorded voice + music), compare before/after.

## Owner's decisions (Dec 16 2026)
- **Where:** the owner's own computer (GPU), through Remote Control. Not this cloud machine, not a rented GPU.
- **Size:** ONE shot first (~5 s), side by side with the 2D original. A full reel only if the owner likes it.
- **Reel:** M11 (Indra Dev called him Govinda): young Shri Krishna, Indra Dev on Airavata.
- **New session** for the test (the glitch-sweep session was too long).

## What we measured (cloud container, Dec 16 2026)
- Blender runs headless from pip: `python3 -m venv v && v/bin/pip install bpy==5.3.1` (Python 3.13), then `import bpy`.
- No GPU here: Cycles CPU 32 samples ≈ 32 s/frame and EEVEE (software GL after `apt-get install libegl1 libgl1-mesa-dri`)
  ≈ 80 s/frame on a trivial 1080×1920 scene → 10+ hours for a 40 s reel. Too slow; hence the owner's computer.
- Higgsfield GPU rental: L40S 71 credits/h, RTX PRO 6000 98 credits/h; balance 0 on Dec 16. HF account has no billing (no HF Jobs).
- The skill pack is prompts only (character-artist, stylized-style, cartoon-style, rigging, animation, lighting,
  camera-cinematography, rendering, compositing, qa-review). It expects Blender MCP; headless `bpy` scripts work the same.
  It ships NO character models: building Shri Krishna / Indra Dev / Airavata is the real work.

## Plan
1. In the new session: `list_computer_folders`, then `request_computer_folder` for the owner's folder (owner turns on Remote
   Control in the Claude desktop app first). On that computer: check the GPU (`nvidia-smi`), install Blender 4.4+/5.x,
   clone blender-skills and copy `.claude/skills` into the working folder.
2. Build the cast as stylized/toon 3D (stylized-style + cartoon-style; EEVEE, toon shading, outline), following the locked
   looks in `series.json → character_looks` (vibrant rule, STYLE_GUIDE 5a):
   - `krishna_young`: deep blue skin, yellow pitambara, red sash, flute, no crown (gold band), peacock feather in the top-knot, ~0.84× adult size.
   - Indra Dev (as in M11's 2D art): golden skin, red sash, gold crown; Airavata: white elephant, red + gold caparison, on a cloud.
3. **Ask the owner before animating** (major characters): turntable stills of 3D Krishna and Indra with AskUserQuestion.
4. Animate and render M11 shot 1 (the hook, 0–5.75 s of `reels/M11/src/timeline_short.json`): golden sky after the storm,
   Indra Dev on Airavata blessing, young Krishna with folded hands, cows. 1080×1920, 30 fps, calm push-in (clean look).
5. Compare: crop the same seconds from `reels/M11/out/M11_INSTAGRAM_SHORT.mp4` (2D) and stack them side by side
   with the 3D shot, with M11's audio; send to the owner. No upload to the app, no change to M11's published master.
6. If the owner likes it: plan a full-reel 3D pipeline (shot list → scenes → batch render on the owner's GPU).
