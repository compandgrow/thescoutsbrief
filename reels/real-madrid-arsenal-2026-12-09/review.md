FIX

# Review: real-madrid-arsenal-2026-12-09 (Arsenal 2-4 Real Madrid, UCL)

Reviewer, 2026-12-10, round 1. I checked the facts against the raw cached pages and read these frames:
- out/review_a.jpg and out/review_b.jpg (contact sheets)
- out/review_f0.jpg (decoded frame 0)
- full-res frames at 4.9, 5.2, 8.5 and 31 s
- the Porto cover for comparison (out/cmp_porto_f0.jpg)

## Fix list
1. **Beat 0 (hook, kinetic): the stamp covers the hook's last line on the cover.**
   - On frame 0 and through the end of beat 0 (review_f0.jpg, review_t5.2.jpg), the "LOVELY SHOOTING" stamp sits over the bottom half of "NO WIN" in "6 GAMES, NO WIN".
   - This is overlapping text on the cover, and "NO WIN" is the stakes half of the payoff.
   - Change: add `"stamp_dy": 40` to the beat-0 card, as fc-porto-liverpool-2026-12-09 did. Use more if 40 isn't enough to clear the line. Then re-check frame 0: the stamp must sit fully below "6 GAMES, NO WIN" with no letters covered.
2. **Beat 1 (compare, "WHO DECIDED IT?"): Konsa's side of the argument exists only in the `sub`, which the template never draws for compare cards.**
   - On screen, Konsa has "GOALS —" and "SUBBED OFF AT 45'". The spoken line has no link between him and the result either.
   - So the question "Mbappé or Konsa?" has no visible reason behind it: the reason is that he was beaten one v one for goal 3.
   - Change: delete the card's `sub`. Add a middle row between GOALS and SUBBED OFF AT:
     `{"label": "GOAL 3: ONE V ONE", "a": 1, "b": 0, "fa": "WON", "fb": "BEATEN"}`
   - Source for the new row: the Guardian ("sent Konsa off towards Holloway Road"), BBC Upson ("You don't leave your centre back, Ezri Konsa, one v one with Kylian Mbappe") and BBC rating text ("Lost the physical battle with Mbappe and was left on the floor"). Add "· The Guardian" to the card's `source`.
   - The card already avoids re-counting the hook's measure (shots), which is good. Keep that.
3. **Beat 5 (outro): the beat is too long and so is the reel.**
   - The beat runs 9.2 s (26.22-35.42), over `pacing.max_seconds_per_beat` 8.
   - The reel runs 36.67 s, over the 28-35 s target. In learnings.md, reels over 35 s have a watch ratio of 0.181 against 0.219 for reels at 35 s or less.
   - Change: cut "Madrid: six from six, top of the table." from the `say`. It stays in the caption. The new say is "Mbappé or Konsa? Send this to the Arsenal fan still counting those seventeen shots."
   - Also delete the outro `sub`. The template doesn't draw it, and once the table line is cut nothing in the reel uses it.
   - Re-voice, re-time and re-render. The reel should come in at about 34 s or less, with beat 5 at 8 s or less. Keep the emote timing sensible for the shorter line.

After these changes, send it back for a round-2 review: frame 0, beat-1 card, timing.json and specs.

## Producer's frame-0 claim
The producer said frame 0 shows only "ARSENAL". That is **not correct**.
- The decoded frame 0 (`ffmpeg -frames:v 1`, review_f0.jpg) shows the full cover: the kicker "ARSENAL 2–4 REAL MADRID · UCL", "ARSENAL 17 SHOTS / MADRID 11 / 6 GAMES, NO WIN" and the stamp. This is the template's cover logic, `cover = t < beat0.start` (0.05 s).
- The "ARSENAL"-only tile in review_a.jpg is sampled at about 0.25 s, after the cover, when the words start building as spoken.
- This is the same behaviour as fc-porto-liverpool-2026-12-09, which passed with its full payoff on frame 0.
- The first-frame rule passes, apart from the stamp overlap in fix 1.

## 1. Facts (raw pages opened)
| Claim (where) | Raw evidence | OK |
|---|---|---|
| Arsenal 17 shots, Madrid 11 (hook say and card, caption, share line) | ESPN team stats scrape_8233158d818f "17Shots11"; shots_espn.json has 17 ARS and 11 RMA shots | yes |
| Six games, no win (hook, caption) | data/form/359.json run LDDDDD, 0 W / 5 D / 1 L (recounted), no gaps; BBC scrape_e099df2b1a0f "They have not won in six games, drawing five in a row"; Guardian scrape_9ad2cf2168f3 "failed to win in six games"; ESPN report scrape_73276f8d122e "winless streak to six matches"; trends t1 strong | yes |
| Madrid's first 7 shots, 4 goals, 1.04 xG (beat 2) | shots_espn.json, RMA shots in order: n1 2' Goal 0.06, n2 4' Goal 0.15, n3 9' Off, n7 19' Goal 0.43, n12 45+3' Off, n13 45+3' Blocked, n14 45+3' Goal 0.40. That is 4 goals in 7 shots, and 0.06+0.15+0.43+0.40 = 1.04 | yes |
| Two inside four minutes, 2-0 after 4 minutes (beat 2 say and sub, which is drawn on stat cards) | shots_espn.json goals at 2' and 4'; ESPN report "after just 83 seconds", "two minutes and 34 seconds later" | yes |
| Arsenal after the break: 10 shots, 0 on target (beat 3, caption) | shots_espn.json ARS n16-n28 after 45': 10 shots, all Off Target or Blocked; ESPN team stats "3Shots on Goal", all 3 in the first half (n4, n5, n8) | yes |
| Mbappé 2 goals, 3 of 5 on target, 0.83 xG (beat 4, caption) | ESPN player stats scrape_47d29850baf3, RMA forwards row 1: TCH 58, G 2, xG 0.83, SOG 3, SHOT 5, DUELW 5; ESPN match page Match Leaders "K. Mbappé 3 SOG, 0.83 xG, 5"; goals 2' and 19' | yes |
| Raya denied the hat-trick (beat 4) | ESPN commentary scrape_25a9880ff41e 90'+3' "RAYA DENIES MBAPPE HIS HAT-TRICK!" | yes |
| Konsa off at 45' (beat 1) | ESPN match page scrape_c5a82e300dc4 substitutions "W. Saliba / E. Konsa 45'"; BBC rating "Replaced at half-time" | yes |
| Madrid 6 from 6, top; Arsenal 9th, out of the top 8 (outro say, caption) | ESPN table "Real Madrid 6 6 0 0 +12 18", "Arsenal 6 3 2 1 +3 11" (9th); BBC "won six out of six", "Arsenal drop out of the top eight"; trends t2 strong | yes |
| 50 v 23 box touches; only 3 on target (caption) | ESPN team stats "50Touches In Opposition Box23", "3Shots on Goal6" | yes |

- Sources are ESPN, BBC and the Guardian. No club-leaning papers are used and no grades appear on screen.
- Names match the data: Mbappé, Konsa, Raya, Saliba.
- Nothing is taken from `rejected`: Mbappé's 12-start and 8-game streaks, "first ever win over Arsenal", the 1963 stat and transfer talk are all left out.

## 2. Watch it
- There is no blank or empty card.
- Captions stay in sync with each card's topic.
- The kinetic words land as spoken and no line is clipped. The only overlap is the stamp in fix 1.
- Emotions fit each beat: smug hook, neutral then shocked at the question, excited for the 7-shots card, laughing then smug for the banter, excited for Mbappé, happy then smug for the outro.
- Drawn `sub` lines are verified: the banter card's "Arsenal after half-time" and the stat card's "2–0 after 4 minutes".
- Undrawn `sub` lines: compare (fix 2) and outro (fix 3).

## 3. Hook
- "Arsenal out-shot Madrid seventeen to eleven. Six games, no win." is 10 words, the maximum.
- "Seventeen" is captioned at about 2.0-2.5 s and "to eleven" at about 3.0 s. The payoff (the out-shot paradox) lands at about 3 s.
- It uses the same whole-number measure for both clubs plus the `best_angle` t1 stakes, with no xG on the cover.
- The cover shows the whole payoff. Pass once fix 1 is in.

## 4 / 5a / 5. Tone and banter
- result_context.banter is true: a favourite beat a rival.
- There are 3 jabs, each backed by a number:
  - the "LOVELY SHOOTING" stamp (17 shots, lost)
  - "Ha! … ten shots. Zero on target."
  - the share line ("still counting those seventeen shots")
- Konsa is treated on his on-pitch numbers only.
- No swearing, nothing personal, no injuries, nothing on the red lines.

## 6a / 6 / 6b. Trends
- trends.json exists. fan_buzz.status records the Reddit attempt and the RSS 404s.
- There are no fan-opinion claims.
- Trend claims are t1 (six without a win, strong; recounted in form 359) and t2 (six from six, strong).
- The beat-1 question uses t3 (Konsa left one v one with Mbappé, strong).

## 7. Specs
- 1080x1920, H.264 30 fps + AAC 44.1 kHz stereo.
- 36.67 s long: under the 40 s max but over the 28-35 s target (fix 3).
- 6 beats (5-8 allowed), about 70 spoken words (max 110).
- Integrated loudness −14.6 LUFS.

## 7d. Motion and share line
- The hook is a kinetic card.
- The share line is in the outro say and is the caption's last line before the hashtags.
- The two-name question is beat 1 itself, at 5.7 s. The learnings target is about 5 s, so this is close; not blocking.

## 8. Caption
- caption.txt exists. The first line has the hook and the question. There are 9 hashtags.
- Every number is checked above. No unsupported claims.
- After fix 3, the caption still carries "6 wins from 6, top of the table", which is verified.
