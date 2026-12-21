# Carousel rules: how we make carousels, 10 at a time

Owner's method (Dec 21 2026). Every carousel follows it; the app shows this page under Docs → Carousel rules.

## 1. Plan a batch of 10
- Claude writes the next 10 carousels at once (codes in order, e.g. C11–C20): 7 slides each, ~15 words max per slide, simple catchy
  English for an Indian audience, respect + accuracy rules, every verse ref in the caption and the first comment, a comment-a-word ending.
- Mix: stories from our best reels, new stories, list posts ("5 things…"), festival posts. One carousel a day, its own lane.
- Colour: one colour on every slide of every carousel, the channel's saffron/orange for all scriptures (`series.json → carousel_palette`).

## 2. Which slides get a picture
- Every slide gets a picture EXCEPT the one key proof slide (the main verse), which stays a deep colour slide so the proof stands out.
- List posts may have a picture on all 7 slides.
- A "popular belief" slide shows the belief as people imagine it (and says so in its label).

## 3. One prompt per picture, in a fixed format
Claude writes one combined file per batch, `docs/carousel_lab/GEMINI_PROMPTS_<first>_<last>.md`, and sends it ONCE.
Each picture has:
- **The prompt** (copy the whole block into Gemini, Nano Banana Pro):
  - `SCENE`: exactly what the slide's words say, as a literal scene: who, where, when, light, action, faces.
    Show the thing itself (if the slide says Surya Dev, show Surya Dev, not clouds; an ear, not an earring).
  - Characters always in their APPROVED looks (`series.json → character_looks`, `art/chars.js`), written out in full every time.
    Always give skin colour too (Gemini otherwise paints Shri Rama blue: his approved skin is natural warm light-brown; only Lord Krishna is deep blue).
    Ask the owner before showing a MAJOR character who has no approved look; say at the top which looks Claude chose for minor characters.
  - `LAYOUT`: every face in the upper half (verse slides: the top third); the lower part calm and darker, for the words.
  - `STYLE`: the batch's image style, word for word, in every prompt.
  - `MUST SHOW`: the 2–4 things that make it right (the audit list): counts, colours, who does what.
  - `AVOID`: text/letters/logos, borders, modern objects, extra fingers/arms/heads, more than two arms on gods, blood, mocking faces.
- **Check it**: the same must-show list as tick boxes.
- **If wrong**: one line to send in the same Gemini chat: "Keep everything else exactly the same. Fix only this: …".

## 4. The owner makes the pictures
- Generate each picture, then check it with its list AND this general audit:
  1. Does it show what the slide SAYS? Someone reading only the slide would say "yes, that's it".
  2. Right people, right looks and colours, right COUNT (count heads, princes, lamps).
  3. Gods: correct form (two arms unless stated), dignified faces.
  4. No text or fake letters anywhere (scrolls, flags, walls, manuscripts).
  5. Bodies: hands with five fingers, no extra arms or legs, no melted faces, eyes look right.
  6. Faces in the upper half (top third for verse slides); nothing important at the bottom.
  7. Ancient India only: no modern objects.
  8. Same style as the rest of that carousel; no border or frame.
  9. Nothing gory or frightening.
  10. Vertical 4:5, at least 1080 × 1350.
- Wrong? Send the "If wrong" line in the same chat (max 2 tries). Still wrong: start a new chat with the full prompt. Still wrong: tell Claude, who rewrites the prompt.
- Save as `<code>_<slide>.jpg` (e.g. `C14_3.jpg`) and send ONE zip for the whole batch.

## 5. Claude checks and builds
- Claude audits every picture again (zooms in to count and check faces/looks), places each on its real slide with the words, and checks
  that no words cover a face (it can lift a picture with the slide's `bg_css`).
- Claude sends back ONE list of redos, each with its fix line. Gemini pictures are our own: no credit line.
- Then: `REEL=<carousel dir> python3 studio/engine/py/carousel.py`, check the slides, `python3 scripts/carousel_upload.py <codes>` → For you (review).

## 6. Look test (C01–C10)
- Odd codes: oil painting (Raja Ravi Varma tradition) + text style Desi Art Serif (`desiserif`).
- Even codes: graphic novel art + text style Desi Art (`desiart`).
- After all 10 are posted, compare saves, shares, comments, follows and reach per style; the owner keeps one for every later batch.

## No numbers on the slides (owner, Dec 21 2026)
No slide counter ("1/7"), no "02 · ONE" / "TWO" labels, no giant numeral on colour slides. Instagram already shows the swipe dots. Desi Art and Desi Art Serif hide them (`.num`/`.ch` in `engine/js/carousel_fill.js`). A list post may still say "5 things…" in its words.

## Posting time: 12 hours from the reels (owner, Dec 21 2026)
Each platform's carousel goes out at least 12 hours from every reel on that platform (Instagram from Instagram reels, Facebook from Facebook reels), at the time farthest from them (about 10:00 IST when the reels are at 22:00). A day with no such time gets no carousel; a carousel that a reel later lands near is released and placed again by the autopilot.
