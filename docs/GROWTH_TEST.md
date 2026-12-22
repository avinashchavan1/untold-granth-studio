# Growth test: turn viewers into followers (owner, Dec 22 2026)

The owner asked (Dec 22 2026) to try the growth plan on the next 5 reels as a test.
Plan doc: "Untold Granth growth plan" (Claude Doc, Dec 22 2026).

## Why

Stats refreshed Dec 21-22 2026:

| | YouTube | Instagram |
|---|---|---|
| Views, all posts | 20,437 | 37,435 |
| Followers on Dec 22 | 30 | 14 |
| Followers per 1,000 views, lifetime | about 1.5 | about 0.4 |
| Followers per 1,000 views, Dec 14-22 | about 1.1 (+6 on 5,422 views) | 2 new |

The only ask to follow comes in the last 2-3 s. On YouTube Shorts under 60 s, about 46% of viewers are still
watching at the halfway point and only 13-29% in the last 5%, so most viewers never hear it.

## Which reels

The next 5 NEW reels made after Dec 22 2026 (any series). Reels already rendered or scheduled keep their audio:
changing them would mean new takes and a new render. Add each test reel's code to
`studio/series/untold-ramayana/series.json → experiments.growth_test.test_reels` as it is made, with its title type
(`en` or `hinglish`).

## What changes in each test reel

1. **Series ask in the middle.** One short narrator line (2-3 s) right after the first reveal (about 40-50% in),
   naming the series and episode and asking viewers to stay with the channel. Platform-neutral wording, so one take
   serves YouTube and Instagram (the engine splits follow/subscribe only for the end `cta` shot), for example:
   "ये है अनटोल्ड महाभारत, भाग <n>। ऐसे सच हर रोज़, चैनल से जुड़े रहिए।"
   Mark the shot `"series_ask": true` (not `cta`). Keep the clarity rule: the line must not break the story's flow.
   The end CTA (follow / subscribe) stays as it is.
2. **Episode number.** Series name + episode number on the cover stamp and at the end of the title, like a show
   ("Untold Mahabharata #12"). Each episode stays a complete story on its own (no split parts).
3. **Two-choice end prompt.** `engage.prompt = "debate"` with two named sides (e.g. "Valmiki's Sita or Tulsidas's?").
   The Dec 18 reel with this kind of question got 8 Instagram comments; every other reel got 0-1.
4. **Title language.** Test reels 1, 3 and 5 get a Hinglish YouTube title (Roman Hindi, as people search, e.g.
   "Karna ka janm kaan se nahi hua | Mahabharata #Shorts"); reels 2 and 4 keep English. This is a test exception
   to the "English for every written word" rule for these titles only; cards, captions and subtitles stay English.

## How to judge it (after the 5th test reel has had 48 h)

- Main number: new followers per 1,000 views on YouTube and Instagram over the days the test reels are the newest
  posts, against the 5 days before (`follower_daily`; per-reel follower counts aren't stored).
- Views and avg % viewed: Hinglish titles vs English titles.
- Comments per 1,000 views on the test reels vs the Engagement table.
- Watch the retention curve at the series-ask line: if viewers drop there, shorten or move it.

Then ask the owner which changes to keep.

Not part of this test (owner's own steps or separate decisions): pinning the 3 best reels on the Instagram grid,
a collab post, and pausing Facebook posting.
