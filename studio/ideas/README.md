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

## Rules
- A ref in the bank is a LEAD. Before a script, read the whole episode in the text (CLAUDE.md: accuracy first). If the text does not
  support the idea, drop it and say so.
- Texts: Mahabharata = BORI Critical Edition (book.chapter.verse); Bhagavad Gita = CE Bhishma 23–40 (cited as chapter.verse);
  Puranas have no critical edition: cite the Gita Press text (book/skandha.chapter.verse) and say "in the Bhagavata Purana", never "the original".
- Sensitive ideas (Radha, caste, Draupadi): respectful framing, "both are told with devotion", never mockery.
