# Review: story-neymar-2026-12-02 (Scout Files #11, Neymar)

**Verdict: PASS**

Reviewed 2026-12-02 by `reviewer` against reel.json, caption.txt, timing.json, out/reel.mp4, data/stories/neymar-2026-12-02/story.json and the cached source pages in data/research/ (opened all six cited pages myself, not just story.json).

## 1. Facts (each checked in the cached page)
| Beat | Claim (voice / card) | Cached source(s) confirmed |
|---|---|---|
| 0 hook | "PSG didn't want me." (verbatim) | Reuters `scrape_07edeb75c866` ("Did I want to go to Al-Hilal? No. I wanted to stay at PSG. But PSG didn't want me"), BBC 2 Dec 2026 `scrape_bd14fffd39f1` (same words) |
| 0 hook | €222M world-record signing | BBC 2017 `scrape_09f851f68686` ("world record fee of 222m euros (£200m)"), Reuters ("world-record fee of €222 million ... in August 2017") |
| 0 hook | kicker "1 DEC 2026" | Reuters dateline "Dec 1 ... said on Tuesday", Band TV interview |
| 1 | arrived together, were close; then Messi came; card "2017 → 2021" | BBC 2026 ("record-breaking moves to PSG in August 2017", "after the arrival of Lionel Messi in 2021"), ESPN `scrape_0e21d50a6655` ("close when they both arrived at PSG in the summer of 2017"), Guardian `scrape_7a01fe4818e5` ("fast friends when they joined PSG in 2017") |
| 1 card sub | "At first, I connected well with Mbappe. But after Messi went to Paris, things changed." | verbatim in BBC 2026 (Reuters joins with a comma) |
| 2 | Aug 2022, PSG 5-2 Montpellier; Mbappé missed one; Neymar took the next and scored | BBC 2026 ("During a 5-2 win over Montpellier in August 2022, Mbappe missed a penalty ... Neymar took the penalty and scored"), ESPN (two penalties, Neymar "took the penalty and scored", 5-2), Guardian (5-2, Mbappé missed a penalty) |
| 2 card sub | "...grew apart and even argued over a penalty." | verbatim fragment, BBC 2026 and Reuters |
| 3 | Luis Enrique told him to his face he wasn't in the plans | BBC 2023 `scrape_69c79db4f0e6` ("not part of PSG coach Luis Enrique's plans"), Reuters ("Luis Enrique told him directly ... he would not play under him"), quote "he told me everything to my face" |
| 3 voice + card | "...he told me everything to my face. He was the best coach I've ever had." | verbatim (with leading ellipsis) in BBC 2026 and Reuters; attribution line Band TV via BBC & Reuters, 2026 is correct |
| 4 | sold to Al-Hilal, Aug 2023, about €90m | BBC 2023 ("about 90m euros (£77.6m) plus add-ons"), BBC 2026, Reuters ("around €90 million in August 2023") |
| 4 | less than half the fee | arithmetic: 90 < 111 (half of 222), as story.json advised |
| 4 card sub | now 34, back at Santos | BBC 2026 ("Now back at his first club Santos ... the 34-year-old"), Reuters ("The Santos forward ... the 34-year-old") |
| 5 outro | €222m in 2017, about €90m in 2023 | as above |

All quotes verbatim. Every fact has 2 trusted outlets. Nothing from `rejected` is used (no Galtier pecking order, no "sources told ESPN" Mbappé grievances, no City/Barça finances, no salary, no knee injury, no ultras at his home).

## 2. Red lines / `never`
Clean. No private life, money outside football (only transfer fees), health, legal, rumours, cruelty or "exposed/fraud" framing. "Great business." is a light, numbers-backed jab at a transfer loss, not at a person. Caption's "the man who showed him the door" (Luis Enrique) is supported by Reuters/BBC 2023.

## 3. Hook
- Spoken hook: 8 words ("PSG didn't want me." Says their world-record signing.), a quoted verdict that contradicts the €222m fee on the card: an open loop, not the full outcome (Al-Hilal held back to beat 4). Fits `structure[0]` and the freshness rule (1 Dec 2026 news on the kicker and in the quote).
- Payoff timing: voice.wav silence detection puts "PSG didn't want me." at 0.05-1.52 s, well inside 3 s.
- Frame 0 (cover) shows the full hook card: "€222M SIGNING: "PSG DIDN'T WANT ME."" plus kicker and source.

## 4. Structure
Beat 1: 11 words, a new conflict (Messi's arrival) not in the hook; the 15-word quote is on the card, not voiced. Beat 3 voiced quote is 6 words. Outro: two named sides ("Neymar or PSG?") + "Follow for the next Scout File". Host `presenter: frog3d`, `series: scout-files`, frog visible in every frame.

## 5. Watched it (frames at 2 fps, 1/4 fps and full-size stills at 0, 7, 12, 20, 23, 28, 34, 37.3 s)
No clipped or overlapping text, no empty cards; captions track the voice and the card topic; emotions fit (shocked hook, angry steam on the penalty row, smug on the fee). Chapter-card quote subs (34 px mono) are small but readable at phone size. Stat counter animates 0 → 90 correctly.

## 6. Specs
1080x1920, H.264 + AAC 44.1 kHz stereo, 37.63 s (target 30-40, max 45), 6 beats, integrated loudness -14.8 LUFS (LRA 1.6 LU).

## 7. Caption
caption.txt present; every claim is in the reel and sourced; repeats the two-sided question.

## Non-blocking notes (no re-render needed)
1. Outro card `sub` ("€222m in 2017 · about €90m out in 2023") is not drawn: templates/match-reel.html renders no sub for `hook`/`outro` cards (line ~167). Harmless here; a template fix for the future if subs are wanted there.
2. Last ~1.2 s (36.4-37.6 s) shows an empty caption bar over the frog after the voice ends. Cosmetic.
3. The hook line has a ~0.6 s TTS pause before "signing" (speech 1.86-3.41 s, then 4.00-4.63 s), so beat 1 only starts at 5.0 s. Caption highlight matches it, so it is not an artifact, but a tighter hook read would get the new fact in front of viewers before the usual 4-7 s drop. Worth noting for the analyst; not a fail.
4. Card value "90" has no "about"; the label right under it says "about €90m", which is enough. BBC notes "plus add-ons"; "less than half" holds on the reported fee.

I cannot hear audio; spoken text was checked from reel.json / IndexTTS jobs.json and timings from voice.wav.
