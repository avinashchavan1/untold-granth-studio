# Idea bank (owner, Dec 2 2026)

Story ideas from the scriptures, scored for virality. `python3 scripts/idea_bank.py push` loads them into the app
(Ideas page → **Claude's picks**); the owner ticks **Make this**; `python3 scripts/idea_bank.py approved` lists what to make next.
One file per scripture: `<slug>.json` = `{"scripture", "source", "series", "ideas": [{slug, title, hook, ref, why, parts}]}`.

## Score (0–100) = weighted parts, each 0–5
| part | weight | what it means |
|---|---|---|
| surprise | 25 | how hard it busts a belief people hold ("there was no Lakshmana Rekha") |
| fame | 20 | how many people know the character or the popular version |
| emotion | 15 | love, betrayal, injustice, devotion: does it move people |
| proof | 15 | is there one striking verse to show on screen (and a popular line to set beside it) |
| festival | 10 | ties to a date in calendar.json (Shivratri, Janmashtami, Holi, Navratri, Onam...) |
| fit | 15 | fits the channel's best performers: myth-bust of a household story about a famous figure |

Calibration (Dec 2 2026, total views): A53 How Ravana died 2986 · A02 Shabari's berries 2312 · A01 No Lakshmana Rekha 2199 ·
A35 Vali, his own answer 2003 · A07 Hanuman thought Mandodari was Sita 1698 · A03 Ahalya never stone 1257. Household myth + famous figure wins.

## Engage score (0–100, owner Dec 19 2026): will people INTERACT? each 0–5
| part | weight | what it means |
|---|---|---|
| debate | 30 | a fair two-sided question people want to argue in the comments (who was right, what would you do) |
| share | 30 | "send this to the friend who believes X": busts a belief people repeat to each other; festival forwards |
| save | 20 | worth keeping: a list, numbers, a verse to remember, a fact to tell others later |
| comment | 20 | an easy one-word or yes/no reply ("Did you know?", "Comment JAI SHRI RAM") |

**priority = 0.6 × score + 0.4 × engage** decides what is made next (`idea_bank.py approved`).
Each idea also carries `type` (myth_buster, little_known, festival, character, two_texts, numbers, villain_side, women),
`prompt` (the ONE end prompt: question, comment_word, debate, save, share, reply, with `en` + `hi`) and `verse` (the proving line as read online).

## Owner's stories (Ideas page → "Add story")
The owner's notes arrive as `review = pending`. At session start: `python3 scripts/idea_bank.py inbox`; read the text for each; good ones
become bank ideas (push), then `idea_bank.py accept <id> <slug>`; otherwise `idea_bank.py drop <id> "why"` (the owner sees the reason).

## Sources (owner Dec 19 2026: an idea enters the bank only with a readable verse online, Sanskrit + chapter.verse)
No readable text → `needs-source.json` (leads only, never pushed). Scope: all scriptures on the same channel; Puranas top 6 first
(Bhagavata, Shiva, Vishnu, Skanda, Markandeya/Devi Mahatmya, Garuda) + Upapuranas (Ganesha, Narasimha, Devi Bhagavata, Kalika...).
Story types to keep varied: myth-busters, little-known facts, festival tie-ins, character deep-dives, one story in two texts,
numbers in the texts (yugas, distances; no pseudo-science), the villain's side in his own words, women of the texts.
The bank keeps growing every session (target 100+ and on).

## Rules
- A ref in the bank is a LEAD. Before a script, read the whole episode in the text (CLAUDE.md: accuracy first). If the text does not
  support the idea, drop it and say so.
- Texts: Mahabharata = BORI Critical Edition (book.chapter.verse); Bhagavad Gita = CE Bhishma 23–40 (cited as chapter.verse);
  Puranas have no critical edition: cite the Gita Press text (book/skandha.chapter.verse) and say "in the Bhagavata Purana", never "the original".
- Sensitive ideas (Radha, caste, Draupadi): respectful framing, "both are told with devotion", never mockery.

## Rejected ideas (owner, Dec 20 2026)
The owner's Reject button keeps the row (status `dropped`, optional `reject_reason`) and hides it everywhere but the Rejected tab.
Before adding ideas run `python3 scripts/idea_bank.py rejected`: never add the same story again, from any scripture. `check`/`push`
refuse an idea that shares the slug, the optional `"story"` key (e.g. `"story": "sudama-name"`), the first ref, or most title/hook words of a rejected one.

## Approve flow and Claude's verdict (owner, Dec 20 2026)
New ideas (bank + the owner's notes) wait in the **Ideas** tab; the owner Approves (→ Approved) or Rejects (→ Rejected). Reels are made
only from Approved. Every bank idea carries `"verdict": {"v": "make" | "skip", "why": "<one line from our own results>"}`: judge it against
what our posted reels did (views, % still watching at 0:05/0:15, shares, saves on the Dashboard), e.g. a famous figure + a belief everyone
holds did well, narrow detail hooks did not. The verdict is advice; the owner decides.
"Research more" sends an idea to the **Asked Claude** tab with the owner's feedback; `idea_bank.py research` lists them, `answer` replies.
