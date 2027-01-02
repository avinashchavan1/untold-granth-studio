# Hooks: what is tried and tested, and how we use it (research, Jan 2 2027; owner: "learn tried and tested methods ... mould it to our uses")

## 1. Our own numbers (41 YouTube shorts with retention curves; share of first viewers still there)
| | at 3 s | at 5 s | at 15 s |
|---|---|---|---|
| claims ("Kansa was not Mata Devaki's own brother") 25 reels | ~97% | 90% | 51% |
| "Did X really...?" questions, 16 reels | ~96% | 88% | 46% |
**The first line holds. We lose people from 5 to 15 s**, where we stop the story for the source, the popular version and the correction.
Best at 15 s: a deed + its reason (A35 "Rama struck Vali from hiding" 74%, A36 68%, M10 66%); worst: A07 26%, A06 33%, A18 34% (all "Did ... really?").
Careful: small numbers, different lengths and dates; Instagram's view counts (mostly 1,500-2,200 or under 800) say little about the hook itself.

## 2. Hindi/Indian story channels (170 recent shorts of 3 channels, views against each channel's own middle value; titles, as the spoken lines cannot be read from here)
| type of title | shorts | 5x or more above normal |
|---|---|---|
| WHY / HOW did this strange thing happen | 66 | **30%** |
| truth / secret / real story | 12 | 33% (few) |
| yes/no question | 25 | 8% |
| everything else | 67 | 10% |
The biggest: "कुंभकर्ण को आखिर कैसे जगाया गया?" 29 lakh · "गिलहरी के शरीर पर तीन धारियां क्यों?" 24 lakh · "एक कुत्ते ने हनुमान जी को कैसे हरा दिया?" 18 lakh · "विष्णु जी ने गणेश जी को अपनी शादी में क्यों नहीं बुलाया?" 12.5 lakh.
What they share: the weak beats the mighty; a hurt inside a divine family; something from daily life with a divine cause; a famous moment nobody thought about. Same type also failed often ("why did Hanuman ji run from a river" 800 views): the type raises the chance, it does not promise.

## 3. Studies
- Over 105,000 headline versions tested at random on real readers (Robertson et al. 2023, Nature Human Behaviour): each negative word +2.3% clicks, each positive word -1.0%. Loss, hurt and "never" pull more than praise. https://pmc.ncbi.nlm.nih.gov/articles/PMC10202797/
- Nearly 7,000 New York Times articles (Berger & Milkman 2012): awe, anger and anxiety get shared; plain sadness less. So open on hurt, END on awe or warmth. https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf
- Clickbait costs shares: readers feel tricked (Mukherjee et al. 2022; 19,386 headlines: about 81 against 156 shares). The payoff must be true and as big as the promise. https://pmc.ncbi.nlm.nih.gov/articles/PMC8799425
- Instagram: watch time, likes and sends count most; sends matter more for people who do not follow us (Mosseri, Jan 2025). "Skip rate" = left in the first 3 s, no official good value: compare with our own.
- Lists of "viral hooks" on marketing blogs give no proof. Their types, judged for us: below.

## 4. All the types, judged for scripture stories
| type | for us | example |
|---|---|---|
| **WHY/HOW of a strange true event** | **first choice** | गणेश जी की शादी के बाद, उनके सगे भाई ने घर क्यों छोड़ दिया? |
| **the weak beats the mighty** | first choice when the text has it | the smallest one in the hall defeats the strongest |
| **hurt in a family everybody loves** | first choice | brother, mother, son |
| a flat deed + a stake | good (M15, A35) | धर्मराज युधिष्ठिर ने भी, एक बार झूठ बोला था! |
| a daily thing with a divine cause | good: ritual, animal, food, festival | why do we ... |
| "everyone gets this wrong" | good, one per week at most, never for two reels running | कंस, माता देवकी का सगा भाई नहीं था |
| start in the middle of the action | always, for the PICTURE | he is already walking away |
| list ("3 things ...") | carousels, save reels | |
| "Did X really ...?" | no | weakest at 15 s |
| secret / forbidden, "stop doing", money promise, fake shock | never | feels like a trick, disrespectful |

## 5. The mould for every new reel (the hook is 15 seconds long, not 3)
1. **0-4 s:** the strange true event + क्यों / कैसे. A name everybody knows, a plain verb, at most ~12 words. The picture shows it HAPPENING; the card says it in 3-5 words (many watch without sound).
2. **4-15 s: straight into the story.** Who wants what, who is against it, what it costs. A character speaks by ~10 s. NO source, NO "you have heard", NO correction here.
3. **middle:** the surprise; the popular version and the book's name come HERE, as a second surprise, with the verse on screen.
4. **last third:** the answer to the first question, in plain words; then warmth or awe; the last line leads back to the first.
Check: cover the script after 15 s: does a stranger want the answer? Is the answer already told? (must be no.) Is it true to the text? (must be yes.)
Write 8, keep 3 in `hook_options`; note the type in `hook_shape`. After 48 h compare the share still there at 5 s and 15 s on the Dashboard: goal 60%+ at 15 s (now ~50%).
