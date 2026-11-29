PASS

Review round 2 of bayern-munich-hamburg-sv-2026-11-28 (format v5). Reviewer, 2026-11-29.

Round 1 (FIX): 4 items. Trim the hook so beat 2 starts by 10 s. In beat 1, say the number in the first half. Cut beat 1's card to one row. Put the two-name question at the start of beat 2.

## Round-1 fixes

1. **Hook trimmed: done.** `say` is now "Bayern: zero on target. Hamburg: three." (6 words). Beat 0 runs 0.05-3.535 s. Beat 2 starts at **8.614 s**, inside the 10 s limit. The total is **33.27 s**, inside the 28-35 s target.
2. **Beat 1 number in the first half: done.** `say` is now "Hamburg had zero shots until Kimmich's red at forty-four." The beat runs 3.855-8.294 s (4.44 s, under the 6 s `max_s`). From voice.wav silence detection, "Hamburg had zero shots" runs about 3.86-5.49 s, so "zero" comes before the beat's midpoint (6.07 s). It is one sentence of 9 words.
3. **Beat 1 card has one row: done.** The `label` is removed. The card shows only `0` / HAMBURG SHOTS BEFORE THE RED, with the kicker KIMMICH · STRAIGHT RED 44'. The sheets confirm this. The after-red count of 9 shots and 3 on target is now only in the caption.
4. **Question at the start of beat 2: done.** `say` opens with "Kimmich, or the attack?". In the audio it starts at about 8.62 s and ends at about 9.96 s. The `smug` emote is at 1.5 s (about 10.1 s in the reel), just after the question. The card kicker still carries the question.

The IndexTTS jobs.json shows the 3 changed lines were re-voiced with exactly the new texts. voice.wav, mix.wav and reel.mp4 were all rebuilt after reel.json.

## Checks

**Facts.** I re-opened the raw sources. No number changed since round 1.
- **Hook, 0 v 3 on target:**
  - BBC (scrape_73ddabe0a355.json): "Shots on target Hamburger SV 3 Bayern Munich 0".
  - ESPN (scrape_e27c7e8613d6.json): "3 Shots on Goal 0".
- **Beat 1:**
  - shots_espn.json: Hamburg's first shot is n9 at 45'+1'. All 8 earlier shots are MUN.
  - The red card is in scrape_21c4cc519e54.json: "straight red card in the 44th minute".
- **Beat 2:**
  - Shots n1-8 (11 v 11) are all Blocked or Off Target. Their xG sums to 0.40.
  - fcbayern.com (scrape_45ed7170afb0.json): "Bayern's youngest starting XI in over eight years".
- **Beat 3:**
  - ESPN: "Attempts Outside Box 10" and "Shots Blocked 7".
  - BBC: "Total passes ... Bayern Munich 795" and "Attempts out of box ... Bayern Munich 10".
- **Beat 4 (Bornauw):**
  - ESPN leaders (scrape_ddaad72b9681.json): "S. Bornauw D 2 TKL, 5 DUELW 12".
  - xG 0.17 + 0.06 = 0.23 from shots n10 and n16. His position is "Center Right Defender".
- **Names and sources:** names are spelled as in the data. No club-leaning paper is used and no grades are given.

**Watching the reel** (review_a, review_b, review_f0):
- Frame 0 is the full hook card, BAYERN 0 / HAMBURG 3, and works as the cover.
- No text is clipped or overlapping and no card is empty.
- The subtitles are in sync with each card. The emotions fit each beat: shocked, disappointed, neutral then smug, smug then disappointed, excited, happy.
- The xG count-up (0.25, 0.39, 0.40) is the intended animation.

**Hook:**
- "zero on target" is spoken by about 2.07 s (the limit is 3 s).
- The line is 6 words (the limit is 10).
- The payoff is on frame 0.

**Tone and red lines:**
- The red card is stated only as a fact. The hair-pull is not mentioned, and no rejected item is used.
- There are 2 jabs: "Lovely passing, though" (backed by 795 passes and 10/11 shots from outside the box) and "A centre-back" (backed by 0.23 xG). Both are about football, with no swearing.
- There is no banter beat. That is correct, because a favourite drew.

**Trends:**
- trends.json exists. It records the Reddit attempt, which returned RSS 404s.
- Only t1 and t3 are used, and both are strong.
- There is no fan-opinion line, no form claim and nothing from `rejected`.

**Specs:**
- 1080x1920, H.264 + AAC, 33.27 s (target 28-35 s, max 40 s).
- 6 beats (allowed 5-8). The longest beat is 7.17 s (limit 8 s).
- 66 spoken words (limit 110).
- Integrated loudness is -14.8 LUFS, which counts as about -14.

**Format v5 tunable rules:**
- Beat 1 is one sentence with one card row, lasts 4.44 s (limit 6 s) and says its number early.
- Beat 2 starts at 8.61 s (limit 10 s).
- The outro question is 8 words (limit 10).
- All card types are allowed ones.

**Caption:**
- It is unchanged from round 1 and every claim was verified there.
- The first line, "Bayern 0 on target. Kimmich or the attack?", is 8 words and holds the hook and the question.
- It has 10 hashtags (allowed 6-10).
