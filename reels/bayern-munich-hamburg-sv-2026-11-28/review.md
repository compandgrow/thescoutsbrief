FIX

Review round 1 of bayern-munich-hamburg-sv-2026-11-28 (format v5). Reviewer, 2026-11-29.

## Fix list

1. **Beat 0 (hook): shorten the line so beat 2 starts by 10 s.** In format v5, `structure[1]` says beat 2, where the two-name question goes, must start by 10 s, and that is the experiment this reel records. In timing.json beat 2 starts at 11.606 s. Beat 1 is not the problem: it runs 6.335-11.286 s (4.95 s, under its 6 s `max_s`). The hook is: it runs 0.05-6.015 s, with pauses of about 0.4 s between its phrases.
   - Change `say` from `"Bayern: zero on target. Hamburg: three, on twenty-seven percent possession."` to `"Bayern: zero on target. Hamburg: three."`
   - Keep the card as it is (BAYERN 0 / HAMBURG 3). Possession is still shown in beat 3's kicker ("73% OF THE BALL") and in the caption.
   - In the current audio, "Hamburg: three" ends at about 3.7 s. That puts beat 1 at about 4.0-9.0 s and beat 2 at about 9.3 s.
   - This also brings the reel from 36.5 s to about 34.3 s, inside the 28-35 s target. 36.5 s is under `duration_s.max` (40), so the length alone would not be a FIX item.
2. **Beat 1 (proof): say the number in the first half of the beat.** Format v5 wants the beat's number "spoken in the first half of the beat". Now "zero shots" is the last phrase, at about 10.5 s in a 6.3-11.3 s beat.
   - Change `say` from `"Kimmich's red at forty-four: until then, Hamburg had zero shots."` to `"Hamburg had zero shots until Kimmich's red at forty-four."`
   - It stays one sentence of about 10 words.
3. **Beat 1 (proof): keep the card to one row.** Format v5 allows "one card row". The card has a second row, `label: "after it: *9* shots, *3* on target"`, which also counts the hook's own measure again (shots on target). v4/v5 says the proof beat must never do that.
   - Remove the `label` field from beat 1's card, so the card shows only `0` / `HAMBURG SHOTS BEFORE THE RED` with kicker `KIMMICH · STRAIGHT RED 44'`.
   - The after-red numbers stay in the caption.
4. **Beat 2 (story): ask the two-name question at the start of the beat.** The v5 experiment (reel.json `experiment`) puts the question "as beat 2 by 10 s". Now it is the last phrase of a 7.4 s beat, at about 17 s.
   - Change `say` to `"Kimmich, or the attack? With eleven men, Bayern's youngest side in over eight years: eight shots, none on target."`
   - Move the `smug` emote from 5.2 s to about 1.5 s, so it lands after the question.
   - The card already carries the question as its kicker. Leave it unchanged.

After fixes 1-4, re-render. Then check timing.json: beat 1 must be no longer than 6 s, beat 2 must start by 10.0 s, and the total should be no more than 35 s. This needs a re-review (round 2).

## Checks that passed

**Facts.** Every number was checked against the cached raw sources, not only against insights.json:
- **Hook: shots on target 0 v 3.** BBC Match Stats (scrape_73ddabe0a355.json) has "Shots on target Hamburger SV 3 Bayern Munich 0". ESPN team stats (scrape_e27c7e8613d6.json) has "3 Shots on Goal 0". Possession on BBC is 26.8% / 73.2%, said as 27% and shown as 73%.
- **Beat 1: Hamburg 0 shots before the 44' red, then 9 shots with 3 on target.** In shots_espn.json, Hamburg's first shot is shot 9 at 45'+1'. Shots 9-20 contain 9 Hamburg shots, 3 of them Saved. The red card is in the ESPN story (scrape_21c4cc519e54.json: "straight red card in the 44th minute") and in the fcbayern.com report (scrape_45ed7170afb0.json).
- **Beat 2: 11 v 11 Bayern had 8 shots, 0 on target, 0.40 xG.** Shots 1-8 on the shot map sum to 0.05+0.04+0.04+0.02+0.02+0.16+0.03+0.04 = 0.40, with none Saved or Goal. "Youngest starting XI in over eight years" is in fcbayern.com (scrape_45ed7170afb0.json), and trends t1 is strong.
- **Beat 3: 10 of 11 shots from outside the box, 7 blocked, 795 passes, 73%.** ESPN has "Attempts Outside Box 10" and "Shots Blocked 7". BBC has "Attempts out of box 10" and "Total passes 795".
- **Beat 4: Bornauw 12 defensive interventions, 5 duels won, 0.23 xG.** ESPN Match Leaders (scrape_ddaad72b9681.json) has "S. Bornauw D 2 TKL, 5 DUELW, 12". His xG is 0.17 + 0.06 from shot-map shots 10 and 16, and his position there is "Center Right Defender". That supports "a centre-back", and 0.23 is Hamburg's top xG.
- **Names and sources.** Player names are spelled as in the data. No club-leaning paper was used and there are no grades.

**The red card and tone.**
- The hair-pull is not mentioned anywhere in `say`, on the cards or in the caption. The red card appears only as the plain fact "Kimmich · straight red 44'". Nothing mocks it or sensationalises it.
- The rejected items (the Musiala pay-cut story, nationality, Laimer's surgery) are not used, and no injury is mentioned.
- The match was a draw involving a favourite, so `result_context.banter` is false and there is no banter beat. That is correct.
- The reel has 2 jabs, both about football and both backed by a number:
  - "Lovely passing, though" is a self-aware dig at Bayern, backed by 795 passes and 10/11 shots from outside the box.
  - "most dangerous attacker? A centre-back" is backed by Bornauw's 0.23 xG.
- There is no swearing and nothing crosses a red line.

**Hook.**
- The payoff "zero on target" is spoken by about 1.9 s (voice.wav silence detection), within the 3 s limit.
- The line is 10 words, which is the maximum.
- Frame 0 shows "BAYERN 0 / HAMBURG 3" in full and serves as the cover.

**Watching the reel.**
- review_a and review_b show no clipped or overlapping text and no empty cards.
- The subtitles stay in sync with each card's topic, and the emotions fit each beat.
- The beat-2 value counts up through 0.26 and 0.39 before settling at 0.40. That is the intended animation.

**Trend step.**
- trends.json exists. `fan_buzz.status` records the Reddit attempt: three commands, each returning "Reddit RSS error 404" (for /r/soccer/search and /r/fcbayern/hot/).
- No line says what fans think.
- The trend claims used are t1 (youngest XI) and t3 (the red card), both strong. There are no form claims and nothing from `rejected`.

**Specs.**
- Video is 1080x1920, H.264 + AAC, 36.5 s (under the 40 s max).
- There are 6 beats (allowed range 5-8) and 71 spoken words (limit 110).
- The longest beat is 7.38 s, under the 8 s limit.
- Integrated loudness is -14.7 LUFS, which counts as about -14.

**Caption.**
- The first line is "Bayern 0 on target. Kimmich or the attack?", which is 8 words and holds both the hook and the question.
- It has 10 hashtags (allowed 6-10).
- Every claim is in the sources: 73%, 11 shots with none on target, 27% and 3 on target, 0 shots before the 44' red and all 9 after it, 8 shots and 0.40 xG at 11 v 11, the youngest XI, 10 of 11 from outside the box, and Bornauw's 12 interventions with the highest xG on the pitch (0.23, shot-map sum, above Ndiaye's 0.16).
- It makes no unsupported claims and does not mention the hair-pull.
