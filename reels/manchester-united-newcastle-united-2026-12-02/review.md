PASS

Reviewer, 2026-12-03. Reel: manchester-united-newcastle-united-2026-12-02 (format v6). Fix rounds: 0. The producer made these changes before the review:
- The first IndexTTS pass ran 43.63 s, over the 40 s max. Spoken lines in beats 0, 1, 2, 3 and 4 were trimmed. "Then the assist" was dropped, "Scout's pick" is now only on the card, and "hooked" became "off".
- The hook was reordered so the payoff comes first. The old line said "Newcastle four" at about 5 s.
- The player card went from 4 stats to 3. "minutes played 45" was dropped because "replaced at HT" says the same thing.
- The emote times on beat 4 were moved to fit the shorter line.
- caption.txt was not changed. It does not quote any wording that was removed, and every claim in it is still sourced.

## 1. Facts (checked in the raw cached files)
- **Hook, possession 60% and big chances 4–2:** ESPN team stats say "40% Possession 60%" and "4 Big Chances Created 2" (data/research/scrape_812178c19e4e.json). ESPN team-stats page says "4Big Chances Created2" (scrape_6ee93b1e8ec0.json). Spoken as "double the big chances", which is correct: 4 is double 2. The score of 2-1 matches.
- **Beat 1, Barnes 1.17 xG and United 1.32:** ESPN Match Leaders says "H. Barnes 3 SOG, 1.17 xG" and team "Expected Goals 1.32" (scrape_812178c19e4e.json). shots_espn.json players_by_xg gives Barnes 1.17.
- **Beat 2, ten conceded in three league games:** Guardian says "three defeats, 10 goals conceded" (scrape_115d44ecf07d.json). data/form/360.json recounted in the league: L 1-2 Newcastle, L 0-4 Brentford, L 0-4 Liverpool, which is 10 against. The 2-2 at Sporting is in the UCL, so "league" is the right scope. This is trends t1 (strong).
- **Beat 2, 0.81 xG before 88':** recomputed from shots_espn.json as 12 United shots with minute < 88, total 0.81.
- **Beat 3, Mbeumo at half-time, xG 0.29 to 1.05:** recomputed from shots_espn.json, first half 0.29 and second half 1.05. BBC line-ups say "B. Mbeumo 46'" (scrape_f6ee54567b35.json). The ESPN commentary has "Mbeumo Assist" (scrape_4820c18bffbc.json), which supports the caption.
- **Beat 4, Dorgu:**
  - ESPN report: "gave away the ball for Newcastle goal, was replaced at halftime" (scrape_1b4af3958ce2.json).
  - Guardian: "When Patrick Dorgu lost the ball".
  - The opener was at 30' (derived goals).
  - He has 0 shots: there is no Dorgu entry in shots_espn.json.
  - The card says "Scout's pick" and claims no rating.
- Names are spelled as in the data. No club-leaning papers were used. Nothing in the reel comes from `rejected` (no Chapman 1921 line, no "11 without a win" record).

## 2. Watch it (review_a.jpg, review_b.jpg, frame0.jpg, probe stills)
- Frame 0 (the cover) shows the full hook card: "UTD 60% OF THE BALL / BIG CHANCES 4–2 NEW".
- No text is clipped or overlapping. On the player card, all 3 stats are visible above the presenter's head, and the anger smoke stays below the stat row. There is no stamp.
- The beat 4 to outro change is a clean crossfade.
- Captions follow each card's topic.
- Emotions fit each beat:
  - Shocked on the hook.
  - Disappointed on the xG and on Pochettino or the players.
  - Happy on the Mbeumo fix.
  - On Dorgu: disappointed, then angry (anger_worthy, aimed at the error), then smug for the self-aware "Can't defend that."
  - Happy on the outro.

## 3. Hook
"Newcastle: double the big chances. United: sixty percent possession." is 9 words (limit 10). The payoff "double the big chances" ends at about 2.6 s (silencedetect on voice.wav, limit 3 s). Frame 0 shows it.

## 4/5a/5. Tone and banter
A favourite lost: `favourite_lost` is true and `banter` is false. There is no banter beat and no laughing presenter. The only digs are self-aware ones at United, each backed by a number: "All of United: 1.32" next to Barnes' 1.17, and "Can't defend that" after the lost ball at 30'. Anger is aimed only at the performance. There is no swearing and no red line is crossed.

## 6a/6/6b. Trends
- trends.json exists. `fan_buzz.status` records the Reddit attempt (RSS 404 on both the match and club calls).
- The reel makes no claim about what fans think. "Pochettino or the players?" is asked as a question, which matches the fan_buzz theme (confirmed_by the outlets).
- The only trend claim is t1 (strong), and the form recount matches.

## 7. Specs
- 1080x1920, H.264 + AAC.
- Duration 38.70 s. That is under the 40 s max but above the 28-35 target.
- 6 beats (limit 5-8), each at most 8.45 s.
- Loudness -14.8 LUFS integrated.
- Voice: IndexTTS.
- Note: beat 2 runs 8.45 s, slightly over the pacing guide of 8 s per beat. This does not block the reel.

## 8. Caption
caption.txt exists. The first line has the hook and the question. Every number in it is sourced above: 60%, 511/334 passes (ESPN/BBC), 4 v 2, 1.17 / 1.32, 0.81 from 12 shots before Shaw's 88', three defeats and ten conceded, 0.29 → 1.05, Mbeumo's assist, and Dorgu. It has 9 hashtags.

## Notes (not blocking)
- At 38.7 s the reel is 3.7 s over the target range, which matches tonight's sibling reels (36.6 s and 38.5 s).
- Beat 2's compare card puts 10 goals conceded and 0.81 xG on one bar. The values are correct, but the bar lengths don't mean anything.
