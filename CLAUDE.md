# Untold Granth Studio: rules for every session

Short reels (9:16, ~60–75 s) that bust myths and reveal little-known facts from the **Valmiki Ramayana, Critical Edition (CE)**,
for Instagram **@untoldgranth.official** and YouTube **@untoldgranth**. Hindi narration, English everywhere else.
The owner reviews and posts from the app: https://untoldgranth.avinashchavan.com (Vercel since Dec 11 2026; also https://untold-granth-studio-app.vercel.app)

## Start of every session (do this first, ~1 min)
0. **Asked Claude agent (owner, Dec 20 2026), EVERY session, first thing, silently:** spawn one background subagent
   (`run_in_background`, `isolation: "worktree"`) with the prompt in `studio/ideas/ASKED_CLAUDE_AGENT.md`. It answers every idea the owner
   sent back with "Research more" and merges its bank changes. Say nothing about it in chat; carry on with the session's work.
1. `bash scripts/bootstrap.sh` (Python deps for the engine; ffmpeg/Playwright are preinstalled).
2. Read `studio/STYLE_GUIDE.md`, then `studio/series/untold-ramayana/series.json` (rules, cast lock, looks, CTA) and
   `studio/series/untold-ramayana/PLAN_100.md` (posting order). Research notes: `studio/series/untold-ramayana/research/`.
3. Where things stand: the app's Timeline page, or `studio/series/untold-ramayana/reels/stages.json`.
4. To change an OLD reel: restore its recorded audio first, `python3 scripts/audiopack.py pull <ID>` (never re-record).
5. Make a reel with the **make-reel** skill (`.claude/skills/make-reel/SKILL.md`): it has every step and command.
6. **Two reel systems (owner, Dec 24 2026: "current one stays as 2d ... this new one we are planning to use in future for many upcoming reels"):** normal reels = 2D
   (`make-reel`, unchanged, the default). Realistic 3D reels = their own system: skill **make-3d-reel** (`.claude/skills/make-3d-reel/SKILL.md`), engine `studio/engine/b3d`, one-step
   setup `studio/engine/b3d/restore.sh` (kit in the private masters repo, `3d/kit.tar`: never delete it). Everything 3D is saved after every step: code in git, kit + voices + sounds in the masters repo.
   **Both styles stay (owner, Dec 25 2026: "have 2D and 3d styles both"):** never replace or remove one with the other. M22R (Karna) is the first approved 3D film.
   **Where 3D work runs (owner, Jan 1 2027: "strictly do everything in colab and claude cloud"):** pictures, tests and joining on Google Colab, everything else in a Claude cloud session; never render on the owner's Mac.
   **Reuse the 3D models (owner, Dec 25 2026: "i dont want to keep creating them again"):** people, places, props, movement and sounds come from the model library in the make-3d-reel skill; make a new one only when it is not there, and add it.

## Non-negotiable rules (the owner's, learned the hard way)
- **SHORT40 FORMAT (owner, Dec 3 2026): the next 5–10 new reels are ≤ 40 s, crisp, one clear story, the best hook; up to 45–50 s is fine
  when the extra seconds make the story clearer (owner, Dec 3: e.g. a line explaining what a quoted verse MEANS).**
  This overrides, for these reels, the opening śloka, "length follows the information" and the spoken quote cards:
  no source line, no chanted verse, no end card. The proof stays ON SCREEN as an overlay band (Devanagari line + ref, e.g.
  "Harivamsha 48.35"), the narrator says only its meaning in Hindi. Shape (~90–110 Hindi words): 0–3 s hook claim with the card
  on screen from frame 1; 3–8 s what people believe; 8–28 s what the text says, in 2–3 quick beats, verse band on the key beat;
  28–36 s the twist/payoff; last 2–3 s one-line CTA over the art. Visual change every 2–3 s. Citations in full stay in the caption
  and the pinned comment (accuracy rule unchanged). Data behind it (YouTube retention, Dec 3): viewers drop at 5–10 s exactly
  where the source line + śloka start (A89 103%→64%, A03 100%→57%); A35 (no opening verse) kept 90% at 10 s. Compare SHORT40 reels
  on the Dashboard after 48 h: avg % viewed, % still watching at 0:05 / 0:15, views, shares. Every other rule still applies.
  **The owner approved all 9 SHORT40 improvements (Dec 3 2026), built into the engine for short cuts (`timeline_short.json`):**
  1 loop: the last half-second dissolves into the hook's opening art (the spoken FOLLOW/SUBSCRIBE stays, per the endings rule);
  new scripts also write the last story line so it leads back into the hook. 2 a camera beat every 2.4 s on the art (`shortCam`; REPLACED Dec 12 2026 by the clean look's calm camera, see below).
  3 one library track (`short.music`, `music_lib.py short`). 4 big 2–4-word captions (`chunkSub`). 5 covers: question + a 3-word
  stamp, faces large (`thumbnail.zoom` + `focus` + `art_shift`), faces clear of text. 6 pinned first comment carries every verse ref.
  7 topics: bust a belief everyone holds about a famous figure (idea bank "fit"). 8 re-cut unposted reels with `make_reel.py short`
  (script.json `short`: drop / units / en / tight / cta_over_art / music); upload with `masters.py <ID> --short`. 9 Dashboard
  "SHORT40 test" (`series.json → experiments.short40`).
- **CLEAN LOOK (owner, Dec 12 2026: "I don't want that paper burning like effect ... the shots are like burning/breathing ... I was expecting
  characters and environment to look clean and smooth"; picked option 3 of a 3-way M11 test):** every new render uses `LOOK=clean` (the engine default,
  `engine/art/looks.js`): no rough painted edges or brush/paper-grain texture (nothing redrawn every few frames), a still light (no pulsing),
  no drifting dust specks, plain cross-fades (no warm glow wash, no paint-bleed), and a CALM camera: one slow push per shot toward the main
  face, no zoom steps in and out, no handheld sway. **Vibrant characters, always (owner, Dec 13 2026: "I always want characters to look good and vibrant"):** skin, clothes and
  hair clearly different colours, rich costume colours, no heavy tint/"memory" wash over figures (STYLE_GUIDE 5a; `make_reel.py check` 🎨 lines). Posted reels keep their look; `LOOK=smooth` renders the old painted-paper finish.
  **Hi-fi pass (owner, Dec 12 2026: "do all 1-7"):** detailed eyes/hands, soft shading + warm outline, haze on sets, faces framed large in the
  upper third, a light sharpen; new reels set script.json `"fps": 30` and a mood `"palette"`. Drawing rules: `studio/STYLE_GUIDE.md` 5a (PLAYBOOK rule 49).
- **CLARITY THUMB RULE (owner, Dec 3 2026: "the script should be easy to understand and clear"), every script, every reel:**
  a first-time viewer must understand the story from ONE listen, with no prior knowledge. Before recording, check the script:
  (1) who is who: name each person with the respectful form the first time (माता सीता, श्रीराम) and say what they are to each other;
  (2) context before the twist: what happened, why, then the surprise; never jump between moments without "then / so / because";
  (3) one idea per sentence, simple everyday Hindi, no stacked clauses; the English caption says the same thing plainly;
  (4) every beat answers the question the last one raised; the payoff answers the hook in plain words;
  (5) never build a reel by stitching fragments of an old recording: a short is WRITTEN as a short (fresh 40 s script, recorded new);
  (6) read it aloud start to finish as a stranger would hear it; if any line needs the previous video to make sense, rewrite it;
  (7) after any quoted verse or striking line, say in plain words what it MEANS (owner: "what did Mata Sita mean?").
- **3D CHARACTERS (owner, Dec 22 2026: "Go with 3D"):** characters become Blender models finished in OUR illustrated style (ink outline, painted planes, vibrant),
  on our painted sets; never Gemini faces on our bodies (rejected). Setup `studio/engine/b3d/setup.sh`; body + tools `wear.py`, wardrobe `outfit.py`; one file per
  character in `studio/series/<series>/art/b3d/`; frames go to `reel/src/b3d/` (git-ignored) + `b3d.json`, shown with `LOOK=rich` (`engine/art/b3d.js`).
  Karna wears real plate ARMOUR with covered shoulders, never anything like a blouse (owner's reference picture). **Approved Dec 22 2026: Karna (crimson dhoti) and Surya Dev**
  (`character_looks.<who>.b3d`); every other major character's 3D look needs the owner's OK first. Acting: `engine/b3d/acting.py` + one file per reel (`art/b3d/m22.py`);
  frames render coarse to fine with four workers (~5 s a frame overall). M22 is the first full 3D reel (trial; its reviewed 2D version is untouched).
  **REALISTIC FIGURES FIRST (owner, Dec 22 2026: "3d figures are not at all looking real - can you first upgrade them and then we make the reels out of it"):**
  no more 3D reels until the realistic looks are approved. This replaces the ink-outline/painted finish: `engine/b3d/real.py` (photo skin + pores, light under the
  skin, wet eyes, true hair strands, real metal, stones and silk, studio light), one `<who>_real.py` per character (**Karna's realistic look APPROVED Dec 23 2026**, `karna_real.py`, stills `reels/_rich_looks/3d_karna_real_v4*.jpg`; the other characters follow in exactly his finish, each shown to the owner before a reel uses it). **Faces must read as INDIAN (owner, Dec 23 2026: "that guy looks like chinese, make it indian looking, his eyes and face"): never shape a face by eye alone.** `facefit.py` solves the face from measurements of real Indian men (eyes 31 mm wide, 33 mm apart, high bridge; race macro asian = 0), `sculpt3.py` seats the lids, cuts the lid fold, adds kajal + sun tilak and `facemm` checks the finished face; then thick low black brows, a full moustache, black wavy hair, warm brown skin and eyes. Eyes `eye3.py` (human-size iris, clear cornea,
  `gaze()` to one point; turn the head toward the camera so the eyes turn < 12°), hair/beard/moustache `hair3.py`, cloth/gold/pose/palace/film finish `look3.py`
  (`run3`); still: `python3 karna_real.py face|half|full out.jpg 1350 40` (~5-7 min on 4 cores).
  **Realistic figures that move and speak:** `speak.py` (`perform3`: head, gaze, blinks, breath, gestures; lips from ElevenLabs forced alignment, 13 mouth shapes),
  example `art/b3d/karna_talk.py`; `cut3.py` turns the frames into a film (15 fps, `--smooth` makes 30). About 20-30 s a frame at 720x1280, 5 samples; run at most ONE test
  figure beside a film render (two more double its time). Real silk folds `look3.drape3`, muscles `sculpt3.muscles`, flowers/feather/flute/bow/beads/old man's hair `props3.py`.
  **EVERY FACE IS A DIFFERENT PERSON (owner, Dec 23 2026: "arjuna and surya dev looking same, just color change"):** never reuse one set of face measurements for two characters. `facefit.py` takes each person's own goals + `base` shapes (head-square, hollow cheeks...);
  then his own brows (`s.browfit` arch/tilt/wide), eyes, hair length and wave, moustache or beard, age and build. Arjuna = young, lean, long, fierce straight brows; Surya Dev = broad, full, a father and king, open honey eyes, great curled moustache; Shri Krishna = soft oval, CALM and DIVINE:
  open soft eyes, a warm closed smile, rosy lips, even skin, soft front light (`s.light`). **3D CAST LIBRARY (owner, Dec 25 2026: "save the faces/models so that next time same character you can use on what we have chosen"):** every chosen person is one locked file, `series/<series>/cast/people3d/<who>.json` (`engine/b3d/castlib.py list | check`); the same character uses that same face in every film and costume, the crowd too gets nobody's face twice.
  **References (owner): take the look mainly from TV shows (hair, expression, crown, light, how each carries himself) and the texts' own descriptions; no paintings; never copy an actor's face or a show's exact costume design.** The same way for every other character.
  **Feelings (owner, Dec 23 2026: laugh, cry and "any other expression ... based on scene"):** `moods.py`: calm, smile, laugh, weep, cry, sad, anger, rage, fear, surprise, doubt, pride, devotion;
  `prepare(s)` before `speak.ready`, then `tears(s)`, `creases(s)`, and `act(s, t, cam, [(0, 'calm'), (.7, 'laugh', .95), (3.1, 'weep')], life)`. The owner chose the QUIET cry (`weep`: wet eyes, one tear) for Karna; `cry` only for the most painful scenes.
  Drafts waiting for the owner's OK (Dec 23 2026): `surya_real`, `krishna_real`, `arjuna_real`, `brahmana_real`. The new faces of Arjuna, Surya Dev and Shri Krishna got the owner's "Good" as drafts. **Karna's voice (owner, Dec 23 2026): Ruhaan, heroic mythology** (`cast.json → karna`).
  **First full realistic 3D reel = M22R (Dec 23 2026; Karna speaks two lines, 30 fps, 22 shots in 3D places).** The owner gave full freedom for set design. Steps: shots + cameras in one file
  (`untold-mahabharata/art/b3d/m22r.py`), 3D places `engine/b3d/sets3.py` (one still per shot from the same camera: river steps, bedchamber, golden sky), figures alone on a clear background, words = `render.js overlay`,
  film = `engine/b3d/reel3.py` (joins, 30 fps, sound). Rendering: `farm3.py` here, `helper.sh` on helper sessions (ask the owner first; four helpers + this one = 944 frames in ~1 h);
  helpers exchange frames through the private HF repo folder `tmp/<ID>`, delete it when the film is approved.
  **Speaking shots (owner, Dec 23 2026: "open his mouth more", "more smooth and contextual to the lines spoken"):** `lips=dict(open=1.6, jaw=.36, soft=.022), fps=30` (true 30 fps; 2.0/.6 looks like shouting).
  Act the MEANING of every phrase: a mood per phrase (`moods.py`: ask, resolve, give, respect, knowing), the eyes change first, a blink on each change of thought, ONE nod on the key word, a hand that stays in the picture (`give`, `heart`).
  Before acting a scene, look at how the TV versions play it on YouTube (stills from i.ytimg.com work here, the videos do not play): manner only, never the actor's face. Test 5 moments with `AT=...` first; `PART=k/N` splits one shot over machines.
  **FILM CAMERA for the 3D films (owner, Dec 23 2026: "there are no camera angles ... characters are feeling boring and static"; replaces the calm-camera rule for 3D films ONLY):**
  cinema mix filmed the way Star Plus's Mahabharat does it (angles and pace only): wide, low angle for power, over the shoulder, profile, close-ups of eyes and hands; the camera glides, circles or rises when the story needs it.
  Pace mixed: quick hook, slower in feeling, quick at the reveal, a new picture about every 2 s. Bodies ACT: walking and turning with a moving cape, two people in one picture looking at each other, waking from the dream, giving the armour.
  Light golden and glowing (the river scene stays noon, as in the text). Armour: the blade, his calm face, golden light, then it lies in his hands; no blood. The brahmin at "I already know": only a shocked close-up (no Indra Dev form).
  Up to 75 s. EVERYONE speaks his own lines (Surya Dev = Indrajeet, the brahmin = Yatin: picked by Claude). Sounds: river + temple bell, steps + armour, deep hits at the laugh and the gift, silence before the reveal. Effects: a little (slow motion at one or two moments, soft sun glow, a few petals).
  Order: a ~10 s test of the river scene (M22R shots 8-10) first, the owner checks it, then the whole film.
  **TRUE COLOURS + AUDIT EVERY FRAME (owner, Dec 23 2026, after the river test: "this is something crazy ... match the true colours and then render full length"; "you have to audit every frame"):** the film camera look is approved, but the grade pushes no colour:
  skin, black hair, white, gold, cloth and blue sky stay as in the approved pictures (`cine_reel.py`; lamps behind people are warm white, never yellow). Before the owner sees a film, look at EVERY frame (sheets of all frames) for wrong hands, fingers, legs, feet, faces, eyes, cloth and props, and fix them.
  **MOVEMENT + CUTS (owner, Dec 24 2026, after the first full film: "the body movement ... not smooth ... too many camera angles and too many cuts"; replaces the pace above):** 3D films are 60 fps.
  About 14 shots in a ~68 s film (~5 s each, was 38), ONE slow gentle camera move per shot from simple front and side angles. Bodies move slow and royal: few, big, flowing movements that start and settle softly; walking, turning, hands, head
  and standing still were ALL stiff, so walking, turning and gestures come from recorded movement of real people (free motion capture whose licence allows our use), slowed down; people who stand breathe, shift weight and sway.
  The longest, calmest shots: Surya Dev's warning, the brahmin asking, Karna's laugh, the giving of the armour. Voices, words, music and length stay. The owner checks one finished 10 s scene (the river) at 60 fps before the whole film is rendered.
  **River scene approved (owner, Dec 24 2026: "everything is spot on, crazy good", except Karna leaning back while he stood): this movement (recorded people, 2 calm shots in 12 s, 60 fps) is the standard for all 3D films.**
  **MISTAKES COST RENDERS (owner, Dec 24 2026: "i hope you are learning from your mistakes and keeping note of all of them"):** before ANY full 3D render pass the GATE at the top of the `make-3d-reel` skill (rough moving preview
  to the owner, posture, every shot at its first/middle/last/fastest picture, looks frozen, disk + online saving), and write every new fault into its table the same day, with the check that would have caught it.
  Also check HOW EVERY BODY STANDS before sending: hips over the feet, chest upright, no odd leaning, natural knees ("from next time check such issues too").
  **WHO STANDS IS STILL (owner, Dec 24 2026, full film: "standing characters are just shaking for no reason"):** standing people breathe softly and shift their weight very slowly, nothing else; no trembling, no head bobbing with the voice.
  `wobble.py` must say `calm` for everybody before a render (gate 6); a finished film is corrected with `steady.py`, without rendering again.
  Film files: shots + cameras + acting + sound in one module (`art/b3d/m22f.py`), people `cine3.py`, places `cine_set.py`, joining + colours `cine_reel.py`, sound `cine_sound.py`, one machine's share `cine_helper.sh`. 30 fps first, then a real 60 fps version to compare.
- **HOOK RULES (owner, Dec 17 2026, from "The Instagram Hook Guide" + our own views): state the myth-bust as a FLAT CLAIM, not a yes/no question**
  ("Kansa was not Mata Devaki's own brother." 1,915 IG views vs "Did Mata Sita really have a swayamvara?" 340), and BROADEN it: line 1 names a figure
  almost everyone knows + a belief everyone holds; the narrow detail after 3 s (narrow hooks like Sugriva's cave year got 177). script.json `hook_broad`
  says who + which belief; `make_reel.py check` prints 🪝 warnings. Details: STYLE_GUIDE 3a.
  **Default hook shape (owner, Dec 18 2026, liked M15):** line 1 turns the figure's best-known quality into a flat surprise ("धर्मराज युधिष्ठिर ने भी,
  एक बार झूठ बोला था!"), line 2 adds a strange stake the story pays off ("और धरती ने, उसी पल गवाही दी।"). Never a Sanskrit phrase as the hook. STYLE_GUIDE 3a rule 5.
  **BETTER HOOKS (owner, Jan 2 2027: "our hook is not at all good ... learn tried and tested methods"): read `studio/HOOKS.md` before every script.** Line 1 = the WHY/HOW of a strange TRUE event about somebody everybody loves
  ("गणेश जी की शादी के बाद, उनके सगे भाई ने घर क्यों छोड़ दिया?"); then 4-15 s straight story, a character speaks by ~10 s; source, popular version and correction only in the middle; the answer in the last third. The first picture shows the event happening.
- **SAFE ZONE + BUILD-UP MUSIC (owner, Dec 17 2026, from a creator's retention video; approved after a NOW vs PROPOSED test on P02):** the verse
  band moved up out of Instagram's username/caption zone (it sat under them), just above the captions; captions lifted to 1450 and kept clear
  of the like/comment rail; the band's reference always names the text once + the verse number (A107 had shipped without numbers: fixed).
  Short cuts' music builds into the reveal (soft and dark, rising, a breath, the peak, settle) on a track section whose own swell lands there.
  New reels + A107/P02; the reels already scheduled keep their old layout. Skipped from the same video: a countdown timer (bait in a story
  reel) and "comment X for a DM" (needs an auto-DM bot). Zooms: already calm since the clean look. PLAYBOOK rules 52-53.
- **Accuracy first.** Every claim cites CE kanda.sarga.verse, read in the text itself (enjoylearningsanskrit.com
  book-N/chapter-M is the CE source we use). Absence claims ("not in Valmiki") need the whole episode read. When unsure, drop the claim.
  Name later sources with respect (Tulsidas's Ramcharitmanas, Hanuman Chalisa): "both are told with devotion", never mockery.
- **Show the audience the actual words.** Whenever a reel names a source, quote it: the popular version's exact line
  (e.g. Hanuman Chalisa chaupai 18 "जुग सहस्र जोजन पर भानू। लील्यो ताहि मधुर फल जानू॥") AND the key Valmiki verse it is compared with,
  each as a quote card: source + verse number, Devanagari (font Mukta), transliteration, English translation; the narrator reads it.
  Devanagari quotes are the one exception to "English on screen". Reference: A89 shot 11.
- **Open with the śloka (owner's format, APPROVED Nov 21 2026 on A07/A89; use it on every new and unposted reel).** Shot 2: the narrator FIRST names the source ("वाल्मीकि रामायण, <kanda>, सर्ग <n>।",
  source card), THEN recites one Sanskrit verse from that sarga very expressively (verse card: "Valmiki Ramayana · <Kanda> k.s.v",
  Devanagari in Mukta, English translation), then "ये है असली कहानी।". Pick the verse the payoff rests on (or the most striking one;
  one śloka, about 7–11 s). Copy the Devanagari from the CE page, never from memory. Only this line (`sloka_unit`) may use the
  expressive tags ([reverently] [slowly], [with deep devotion] [chanting], [solemnly] [expressively]); record one take with each,
  pick the take with the most pitch movement and intact words, pin it with `force_take`; the shouting guard still applies.
  Reference: A07 and A89 shot 2 (`slokaSource` in studio/engine/art/templates.js).
  The śloka is recited by the narrator Rudra (owner's pick after a 6-voice audition); no separate śloka voice.
  **A/B TEST (owner, Nov 27 2026): śloka position.** A35 + A34 use the "proof" format (no opening verse; right after the first reveal
  the narrator says "वाल्मीकि के शब्द:" and recites ONE half-verse ~5 s over the story art, verse band visible from frame 1;
  `derive_reel.py` spec `proof`); A36 + A103 keep the opening śloka. Post alternating A35, A36, A34, A103; compare at 48 h on the
  Dashboard ("Śloka format test": avg % viewed, watching at 0:05 / 0:20). Every other reel keeps the opening śloka until the owner decides.
- **Length follows the information:** 60–90 s is typical, up to ~120 s is fine when the evidence needs it. Never cut a quote,
  a citation or a step of the story just to be shorter.
- **Scripts: never ask for approval (owner, Jan 2 2027: "dont ask me about script from next time"), 2D and 3D alike.** Claude writes the script, checks it against the text and every rule here, and goes straight on; the owner sees it in the finished film (or the rough preview). Ask only if the text contradicts the idea the owner picked.
- **Voices: Claude picks, no auditions (owner, Dec 23 2026: "You just pick what's seems best to you so you keep moving forward").** Choose the best-fitting ElevenLabs voice for every character, major or minor,
  record it in `cast.json` and say which one was picked; never wait for a voice choice.
- **FACES: THE OWNER'S STANDING RULES (Jan 2 2027: "after telling so many times, you still re used karna face"; "make things rules in your rules - i dont want to explain you again and again"). Every 3D face, every film, no exceptions:**
  1. **Nobody looks like Karna, or like anybody else we have.** A new file and new numbers are NOT enough (that is how it happened three times: the solver turns the same ~15 shapes to full for everyone).
     A new lead gets his own `cap` (the common shapes switched off), head shape, skin photo (`tex`), moles (`seed`), brows, lips, hair type and expression, and measures 3.0 or more from every lead (`castlib.py`).
  2. **Look before the owner looks:** `bareheads.py` = the new face without hair, crown or beard beside Karna, Arjuna, Shri Krishna and Ashwatthama. AGAIN after every later change of the face. "Could be his brother" = start over.
  3. **Gods and goddesses look DIVINE** (owner on Mata Parvati: "does not look good and divine at all"): beautiful, graceful, glowing; soft even skin, large calm eyes without staring, soft brows, a gentle closed smile, soft front light, rich clean ornaments. Never stern, plain, mannish, tired or waxy.
  4. **Ganesh ji is SWEET, never scary** (owner: "looks scary than cute"): a baby elephant's face: high round forehead, big dark shining eyes with little white, smiling cheeks, smooth skin, tiny tusks, a playful small trunk. No staring human eyes, no heavy wrinkles or bristles, no thick cut-off tusk.
  5. **Claude judges first and honestly:** enlarge the face and ask "would a devotee love this picture?" and "would a child be afraid of it?". If not a clear yes, redo it and do not send it. Never send a look with a known fault and a promise to fix it later.
- **Ask before choosing the LOOK of a MAJOR character.** Major = `series.json → major_characters`
  (`locked` + `ask_user_when_first_needed`, e.g. Ravana, Mandodari, Vibhishana, Sugriva, Jambavan...). Show stills/audio
  options with AskUserQuestion BEFORE rendering. Locked looks: `series.json → character_looks` (baby Hanuman = style 'g':
  a little human boy, small monkey ears + tail). Minor characters: Claude chooses, then says which was picked.
- **Respect for the divine (owner, Dec 3 2026: "dont tell sita, tell mata sita ... you have to respect gods"):** the NARRATOR never says
  a deity's bare name: माता सीता, श्रीराम, लक्ष्मण जी, हनुमान जी, श्रीकृष्ण, भगवान शिव, भगवान विष्णु, माँ दुर्गा / माता पार्वती (map:
  `series.json → narrator_honorifics`; `make_reel.py check` fails on a bare name). Sanskrit verses and quoted lines stay as written.
  English captions and cards follow the same respect (Mata Sita, Shri Rama, Lord Krishna, Hanuman ji...).
- **Address rule:** characters don't call Rama by the bare name "राम" unless they are elders, gurus, sages or adversaries
  (`series.json → address.plain_name_ok`). Hanuman: "प्रभु / प्रभु श्रीराम" and "माता सीता"; Lakshmana: "भैया / आर्य / भ्राता श्रीराम";
  Sita: "आर्यपुत्र / स्वामी"; others in `address.forms`. `make_reel.py check` flags violations. (The narrator says श्रीराम: see the respect rule.)
- **Keep viewers to the end (owner, Nov 22 2026): every script and every recording must hold attention.** Open with the question in the
  first seconds and promise its answer; end every shot/beat on an open question the next one answers; reveal surprises in steps,
  never all at once; vary rhythm (short lines, a [pause] before each reveal, a character's own voice or a quote card every 20-30 s in
  reels, every 60-90 s in long-form); music rises toward the climax and drops under verses. Calm tags still apply: engaging comes from
  the writing and pacing, not from shouting. Check retention in YouTube/Instagram analytics after 48 h and note where viewers drop.
- **Music follows the situation, from a LIBRARY (owner, Nov 28 2026):** every reel gets a music plan by shot (`score.cues`: hook, verse,
  night, chase, sorrow, climax...), built from library tracks (`python3 scripts/music_lib.py use <ID> --cues "1:epic_pulse,2:night_mystery,8:heroic_strings"`,
  0 credits). Heroic strings (A23) carries the climaxes; `epic_pulse` (owner's reference track: 123 BPM drums + deep bass) for hooks, chases,
  battles. New styles are composed ONCE (`music_lib.py compose <style>`). Voices: `series.json → voice_takes` (1 take; 2 hook/reveal; 3 śloka).
- **Music: a palette, more of it (owner, Nov 28 2026).** The owner loves A23's soaring strings and wants variety: `series.json → score_styles`
  (heroic_strings = A23, devotional_glow, royal_court, night_mystery, battle_epic, tender_sorrow, symphonic); each reel sets `score.style` to fit
  its story, styles rotate across reels, add new ones the owner likes. Music a little louder: `score_defaults` gain 2.3, duck 0.6. Earlier rule, still true:
- **Music is symphonic and pleasing to the ear (owner, Nov 22 2026):** orchestra (legato strings, horns, harp, woodwinds, soft choir) with
  Indian colour (bansuri, sitar/santoor, tanpura, soft tabla), a recurring melody, smooth swells; never harsh hits, booming or distorted drums,
  or shrill highs. `series.json → score_style` is appended to every score prompt (`engine/py/gen_score.py`). Pick the take that sounds best, not only the loudest arc.
- **Narrator = energetic storyteller (owner, Nov 28 2026; replaces the old calm rule, which sounded slow and moaning):** series.json
  `narration_energy: "storytelling"`, cast.json voice_settings (stability 0.32, style 0.6, speed 1.18). Tags: [storytelling] [engaged] [intense]
  [confident] [serious] [curious] [warmly] [pause], plus [excited] [dramatically] for hooks, reveals and climaxes (owner: "some shouting is fine").
  Never [softly]/[thoughtfully], never '…' inside a line. The picker drops only takes whose median pitch is above 300 Hz (screeches). Posted reels keep their audio.
  **A/B TEST (owner, Nov 21 2026): the NEXT 2 reels (A17, A82) use `"narration_energy": "hook_reveal"`:** energetic tags
  ([excited] [dramatically] [intense]) only on shot 1 and shots marked `"reveal": true`, rest calm, shouting guard on. Details and how to
  compare: `series.json → experiments.narration_energy`. Every other reel stays calm until the owner decides.
- **Every voice is ElevenLabs** (narrator and all characters; `cast/cast.json`). `make_reel.py check` fails otherwise.
  Posted reels keep the audio they went out with.
- **English** for every written word (cards, subtitles, titles, covers, captions); Hindi narration only.
- **Endings:** Instagram/Facebook say FOLLOW ("फ़ॉलो करें"); YouTube says SUBSCRIBE ("सब्सक्राइब करें"). Both masters
  are checked by transcribing their last 4 s.
- **Shot 1 carries the hook card** (the question). Every reel gets a cover (`make_reel.py thumb`); faces must be clear of text.
- **Hugging Face storage (owner, Dec 11 2026): start clearing as soon as the account reaches 90 GB.** Uploads run `scripts/hf_storage.py check`
  (deletes old versions of replaced/deleted files at 90 GB; PLAYBOOK rule 46); `python3 scripts/hf_storage.py` shows the space.
- **Storage cleanup, every 3 days (owner, Dec 23 2026; was weekly):** at 03:07 IST the server deletes the HF masters of published reels whose every platform is
  posted or skipped (1+ day after the last post) and frees the space, and their preview videos from Supabase (its free plan holds 1 GB; the app links to the live posts instead); covers and audio packs stay (PLAYBOOK rule 47). A late Facebook catch-up
  needs the master, so post those within a day of the last post. Videos of dropped reels are kept.
- **Never post or publish** to Instagram/YouTube yourself. The owner posts from the app.
- **ElevenLabs key = the one saved in the app (owner, Dec 18 2026):** cloud sessions call ElevenLabs through the app's relay
  (`supabase/functions/eleven`, `localenv.eleven(path)` in every script), which adds the key from Connections → Voices; a new key needs no session change.
- **Secrets:** never ask for keys in chat. They are network secrets on the cloud environment (ElevenLabs, Vercel, Netlify,
  Supabase, Hugging Face); code uses the placeholder `proxy-injected`. No personal info in external requests.
- **No model IDs** in commits or code. Commit messages end with the session's attribution lines.
- **Keep everything updated in git (owner, Nov 22 2026):** commit AND push after every meaningful step (research notes, script, art,
  timeline, cover, stages, desk rows, cast, engine/app/script changes), not only at the end; never leave untracked or unpushed work.
  Shared changes also go to the storyreel-studio template right away (template_sync + push). Audio lives in the HF audio packs, not git.
  **Merging (owner, Nov 22 2026): Claude merges its own work to `main` in both repos** (open a PR from the session branch, check it is
  clean/green, merge it, then restart the branch from `main`). The owner doesn't need to merge; just report what was merged.
- **Keep the owner updated**: short progress notes in chat, and the live bar in the app:
  `python3 scripts/status.py set --reel <ID> --step N` (1 research, 2 script, 3 voices, 4 music, 5 art, 6 preview,
  7 masters, 8 cover/upload; it also moves the reel's stage in the app: 1 researching, 2 scripted, 3-5 voiced, 6-8 rendered,
  never backwards; review is set at upload); `python3 scripts/status.py watch-render <ID> &` during renders; `status.py idle` when done;
  `--state waiting --task "Pick baby Hanuman's look"` when you need the owner.

## Layout (this repo runs the storyreel-studio template's shared code; the channel lives in channel.json + studio/series/untold-ramayana)
- `channel.json`: identity, handles, hashtags, base text + verse page (enjoylearningsanskrit.com CE), Supabase/Vercel/Netlify/HF ids.
  `calendar.json`: festivals, theme words, weekly days (Hanuman on Tue/Sat) for the posting plan. `PLAYBOOK.md`: the generic rules.
- `studio/` = the reel engine (the ONLY working copy; render here). `studio/make_reel.py` is the CLI.
  - `engine/js` renderer (Playwright), `engine/py` audio (ElevenLabs TTS + music, take picker, mixing, covers).
  - `engine/art/{rigs,sets,templates}.js`: the SHARED art library (figures, sets, source/verse/quote/end cards). Load order per reel:
    reel/src > series/art > engine/art > engine/js.
  - `series/untold-ramayana/art/chars.js`: this series' cast (`Object.assign(CH, …)`) + Ravana, baby Hanuman, Rahu, Airavata;
    `art/bg.js`: old names of library sets (buildPampa, buildMithila, buildHimalaya, buildGanga, shivaBow…).
  - `series/untold-ramayana/series.json`: cast lock, looks, address rule (`protected_names: ["राम"]`), CTA, cast_meta, locations,
    manuscript verse, experiments. `reels/<ID>/src/{script.json,shots.js,timeline.json}` in git; `audio/` in the HF audio pack.
  - `series/untold-ramayana/cast/{cast.json,looks.json,portraits/}`: voices, portraits, who chose what.
- `src/` = the studio app (React + Vite + Tailwind; Supabase). Deploy: `bash scripts/deploy.sh` (Vercel, `scripts/deploy_vercel.py`: uploads dist/ + the vercel.json rules via the API; `channel.json → infra.app_host: "netlify"` would switch back).
- `supabase/` = migrations and edge functions (studio, job, oauth). Project ref `spsrryrycowxmgiofyxo`. Function secrets APP_URL,
  APP_URL_ALT, GITHUB_REPO, HF_MASTERS_REPO, IG_HANDLE are set. Deploy a function via the Management API; `studio` verify_jwt true, `job` false.
- `scripts/`: `sync.py`, `media.py` (an approved reel whose preview/cover changes goes back to review), `masters.py`, `audiopack.py`,
  `cast_media.py`, `status.py` (work panel: `watch-queue A23 A101 …`), `publish_job.py` (GitHub Actions publisher, runs from `main`),
  `source_verse.py <book> <chapter> <verses>` (CE verses from the page in channel.json), `template_sync.py`, `channel.py`.
- Renders are chunked and resumable (15 s chunks, `.done` markers): after a machine restart just run the same command again.

## Ramayana research notes (were in the skill; the make-reel skill is now generic)
- CE books: 1 Bala, 2 Ayodhya, 3 Aranya, 4 Kishkindha, 5 Sundara, 6 Yuddha, 7 Uttara. CE sarga numbers are lower than the vulgate's.
- Verses: `python3 scripts/source_verse.py 6 97 17` (enjoylearningsanskrit.com book-N/chapter-M). Popular texts: Ramcharitmanas at
  ramcharit.in (verbatim text; its page summaries can be wrong), Hanuman Chalisa. Model reels: A53 (battle), A89 (sky/dawn), A07 (palace),
  A23 (night battlefield, Himalaya), A18 (court, quote cards), A101 (two-part reel with `follows`).

## Keep the template in sync (owner's rule)
- After ANY change to the engine, art library, app, backend, scripts, skills or PLAYBOOK, run
  `python3 scripts/template_sync.py /home/user/storyreel-studio --commit` (attach/clone `avinashchavan1/storyreel-studio` first) and push it.
  It copies only shared paths and refuses to commit if a channel detail (name, handles, ids) would leak. Channel details belong in
  channel.json, calendar.json, studio/series/ and this CLAUDE.md.

## Idea bank: more scriptures (owner, Dec 2 2026)
- Same channel, new series per scripture (Mahabharata CE + Bhagavad Gita + Harivamsha; Puranas: Shiva, Bhagavata, Vishnu, Skanda + Devi Mahatmya; owner approved Dec 2 2026). Ideas live in
  `studio/ideas/<scripture>.json` (rubric: `studio/ideas/README.md`), are scored for virality, and the owner approves them on the
  Ideas page. **Approve flow (owner, Dec 20 2026; replaces the Dec 2 auto-approve):** every new idea (Claude's bank ideas and the owner's
  notes) lands in the **Ideas** tab; the owner presses Approve (→ **Approved** tab) or Reject (→ **Rejected**). Claude makes reels ONLY from
  Approved (`python3 scripts/idea_bank.py approved`, after the request queue, before the plan order), links the reel (`idea_bank.py link`) and the
  idea leaves the page for the Board as that reel. Each bank idea carries Claude's verdict from our own results (bank `"verdict": {"v": "make"|"skip",
  "why": "..."}`, shown as a badge); write one for every new idea. `channel.json → ideas.auto_approve` is false. `idea_bank.py push` after editing the bank.
  **Research more (owner, Dec 20 2026):** the owner can send an idea to the **Asked Claude** tab with feedback/a question. Session start:
  `python3 scripts/idea_bank.py research`; read the episode in the text (and our results), fix the bank idea/verdict if needed, push, then
  `idea_bank.py answer <slug> "what I found + my advice"` (plain English, ≤ 3000 chars). The idea stays there until the owner approves/rejects.
- **Made ideas leave the picks, automatically (owner, Dec 19 2026):** a reel made from a bank idea is linked (`idea_bank.py link <slug> <ID>`;
  bank `"reel"` field or script.json `"idea"`); push/approved/top mark linked ideas made and list reels with no idea linked.
- **Reject (owner, Dec 20 2026):** the Ideas page's Reject (optional reason) keeps the row (status dropped), shows it only in the
  Rejected tab (Restore there). Never suggest that story again from any scripture: run `idea_bank.py rejected` before adding ideas;
  push/check refuse a bank idea with the same slug, `"story"` key, ref, or most title words of a rejected one.
- A bank ref is a lead: read the whole episode in the text before scripting. A new scripture needs its own series folder
  (series.json, cast, verse source) before its first reel; ask the owner about any MAJOR character's look/voice as usual.

## All scriptures + engagement (owner, Dec 19 2026)
- One channel for every scripture (no separate accounts). Puranas: top 6 first (Bhagavata, Shiva, Vishnu, Skanda, Markandeya/Devi Mahatmya,
  Garuda) + Upapuranas. The idea bank grows every session (100+ and on); an idea enters only with a readable verse online, else `needs-source.json`.
- Every idea gets an ENGAGE score (debate, share, save, comment) beside virality; priority = 0.6 score + 0.4 engage (`studio/ideas/README.md`).
- Every new reel ends with ONE spoken interaction prompt before FOLLOW/SUBSCRIBE (script.json `engage`; types rotate:
  question, comment_word, debate, share, save, reply); caption + pinned comment carry it. Also: numbered parts, festival greeting reels
  people forward, and the best viewer questions turned into reels. Compare on the Dashboard → Engagement at 48 h.
- Session start: `python3 scripts/idea_bank.py inbox` (the owner's "Add story" notes): verify, then accept into the bank or drop with a reason; then `idea_bank.py research` (ideas the owner sent back with "Research more"): answer each.
- Owner said "All auto" for this work: commit, push, merge, deploy without asking (major character looks/voices: still ask).

## English version (owner, Dec 3 2026: "Okay" to the plan)
- Hindi stays the main channel. NOT separate English posts on the same accounts (duplicates split reach). Once SHORT40 is locked:
  pilot an ENGLISH AUDIO TRACK on YouTube (one video, a second language track) for 3 shorts; ask the owner to pick the English
  narrator first (audition 3 ElevenLabs voices); compare reach with Hindi-only shorts. Instagram has no multi-audio: an English
  account only later, once the Hindi channel is stronger. Check whether the YouTube API can add the track; if not, Studio by hand.

## Carousels (owner, Dec 21 2026)
- Image carousels (1080x1350, 7 slides) posted INDEPENDENTLY of reels: their own lane, one reel + one carousel a day (autopilot puts a
  reviewed carousel on Instagram + Facebook, **at least 12 h from every reel on the same platform** (owner, Dec 21 2026: "minimum 12 hr of gap"; the time farthest from them, ~10:00 IST when the reels are at 22:00; a released/placed-again carousel if a reel lands within 12 h); never YouTube; never on a long-form Sunday). Codes C01, C02... (global), folder
  `reels/<C..>/src/carousel.json` in the source reel's series (`from` = the reel whose art it uses).
- Theme: **Desi Poster** (owner, Dec 21 2026: "for now we start with desi poster"): Teko + Eczar, full-bleed images, text auto-fitted
  to fill its zone (no empty space), photo-less slides = one colour field + a giant numeral. ONE colour on every slide of every carousel: **saffron/orange for ALL scriptures** (owner, Dec 21 2026:
  "orange looks good, shall we not use that for all?"; replaces the earlier one-colour-per-scripture rule): `series.json → carousel_palette` = saffron
  in every series (peacock, crimson, indigo stay available in the style library). Every other look (8 type-led in `engine/js/carousel_fill.js`, 10 in `carousel_styles.js`, editorial and the
  first four in `carousel_themes.js`) is KEPT and browsable in the app (Settings → Carousel styles; Storage `reel-media/carousel_styles/`,
  refresh with `python3 scripts/carousel_styles.py`). Our own app colours/fonts get applied later, as a separate step.
- **Copy: simple, catchy English for an Indian audience** (short punchy lines, everyday words, "Shocked? Swipe and see."), not writing
  for native English readers. Respect + accuracy rules unchanged; every verse ref in the caption and first comment.
- **Images: show EXACTLY what the slide says (owner, Dec 21 2026: "when I asked Surya Dev you show cloud, when asked for ear you show jhumka").**
  The owner generates the images in Gemini (Nano Banana Pro) from Claude's prompts: one prompt per photo slide, the literal scene of that
  slide's words, characters in their APPROVED looks (series.json → character_looks, art/chars.js; ask first for any major character with no
  look yet), people in the upper half (Desi Poster's words sit on the lower half; verse slides: top third), no text/logos, respectful faces.
  Prompts: `docs/carousel_lab/GEMINI_PROMPTS_<codes>.md`; send ONE combined batch. Claude checks each image (matches the words, look, era,
  no modern objects, no garbled text) and asks for a redo. Gemini images are our own: no credit line (owner, Dec 21 2026). Real photos (Pexels; Wikimedia CC BY/BY-SA with a caption credit) only where a
  plain place or object IS the slide. Images live in `studio/assets/photos/carousel/<C..>_<slide>.jpg`.
- **Owner's carousel answers (Dec 21 2026):** goals = saves/shares + new followers + comments/debate; **7 slides**, always the same
  Editorial look; ending = **comment a word**; **less text: ~15 words max per slide**, big letters (details go to the caption); ~~3–4 photo slides~~ **a picture on every slide except the key verse slide**
  (owner, Dec 21 2026: "I'm in for more images"; list posts may have all 7); **one carousel a day**; stories from our
  best reels, new stories, list posts ("5 things you didn't know about…") and festivals. Send the owner ONE combined photo request per batch.
- **HOW WE MAKE CAROUSELS, 10 AT A TIME (owner, Dec 21 2026): `studio/CAROUSEL_RULES.md`** (app → Docs → Carousel rules): plan 10, one Gemini
  prompt per picture in a fixed format (SCENE / LAYOUT / STYLE / MUST SHOW / AVOID) + a Check-it list + an If-wrong fix line, one combined file
  per batch; the owner audits and fixes in Gemini, sends one zip; Claude audits again, places on slides, lists redos, builds, uploads.
- **STYLE TEST (owner, Dec 21 2026): two looks over the first 10 carousels, then keep the winner.** Odd codes (C01, C03, C05, C07, C09) = oil-painting images (Raja Ravi Varma tradition) + text theme `desiserif` (Desi Art Serif: deep scripture colours, warm glow, gold, Rozha One); even codes = graphic-novel images + `desiart` (same colours, Teko). carousel.json `style_test` = oil|graphic. Prompts: `docs/carousel_lab/GEMINI_PROMPTS_C01_C10.md`. After all 10 are posted, compare saves, shares, comments, follows and reach per style and ask the owner to pick one.
- **No numbers on slides (owner, Dec 21 2026):** no "1/7", no "two of seven" labels, no giant numerals (hidden in desiart/desiserif).
- Build: `REEL=<carousel dir> python3 studio/engine/py/carousel.py`; put in review: `python3 scripts/carousel_upload.py C01 ...`.

## Full-length videos (owner, Nov 22 2026)
- **Posting (owner, Dec 5 2026): a long-form video goes to ALL platforms (YouTube, Instagram, Facebook) on Sunday 11:00 IST and gets the day to itself: no short that day** (autopilot, best slot and the scheduler all follow it). No extra gap: our shorts get ~all their views within 24 h (stats_log), so Monday's evening short (~32 h later) is fine.
- NEW 16:9 full-length videos (~10–12 min), never stitched from old reels; 4–6 reels are DERIVED from each. Plan, method and the
  pilot (Vali's death, Kishkindha): `studio/series/untold-ramayana/LONGFORM.md`. Start it in a fresh session: "long-form pilot: Vali".

## Posting
- Timeline page plans the posting days and times (`src/lib/bestTime.ts` + `src/lib/occasions.ts`, data in `calendar.json`):
  - Days: every ordering of the ready reels is scored (≤8 reels: exact); score = festival fit (`calendar.json` occasions:
    Tulsi Vivah, Kartik Purnima, Vivah Panchami, Makar Sankranti, Maha Shivratri, Ram Navami, Hanuman Jayanti...) +
    Hanuman reels on Tue/Sat (`calendar.json → weekly`) + ★★★ reels on weekends + small plan-order cost; `"follows"` pairs stay back to back.
  - Times: an Indian evening-audience prior × the channel's own results (age-normalised).
  - Double posts (owner-approved rule): one reel a day by default; an OPTIONAL 2nd morning post (9–11 AM) only on a major
    festival (weight ≥ 5), when a second ready reel truly matches it and 5+ reels are ready (`doubleCandidate` in occasions.ts).
  - "Festival plan" section: upcoming occasions, the reels that fit, and "make X before <date>". Keep `calendar.json → occasions` updated
    a year ahead (check dates on two panchang sites; mark ±1-day ones `approx`). Plan production so festival reels are ready.
- **Re-shuffle (owner, Dec 6 2026):** Calendar → "Re-shuffle…" clears the scheduled posts of every approved, checked, unposted reel and places
  them all again (`src/lib/reshuffle.ts`, deterministic: planDays + each platform's best hour + test hours); it shows the whole new plan and
  asks before changing anything. Kept: Facebook catch-ups of posted reels, long-form, posts due within the hour. Reels in review are not placed.
- A reel is marked published automatically when both Instagram and YouTube are posted (DB trigger).

## Sessions and tokens
- Up to 3 reels per session (4 when they share sets/characters, e.g. a two-part reel); owner approved Nov 21 2026. Start a new
  session when this one gets long; everything needed is in git, the HF audio packs and the app DB, so nothing is lost.
  The first message can simply be: "next reel".
