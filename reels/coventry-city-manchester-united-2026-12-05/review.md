PASS

Reviewer verdict for coventry-city-manchester-united-2026-12-05 (MUN 3-1 COV, PL), round 1.

## Production fix made before review (producer stage)
- Player card: the two-line name "Bruno Fernandes" pushed the 4th stat tile under the presenter (probe at 19.8 s). Name shortened to "Fernandes" (one line, as in the Caicedo card); all four tiles now clear. No template change.

## Facts (opened the raw files myself)
- **Hook, 11 league games without a win:** ESPN/PA report (scrape_bcf315150ac3) "Pochettino's first win in charge ended the club's 11-match run without one in the Premier League"; ESPN commentary (scrape_29db2677add2) "11 top-flight matches without a win". trends t1 (strong).
- **Hook, 15 v 3 shots, first half:** my recount of shots_espn.json (34 shots): MAN 1st half 15 shots / 1.41 xG / 3 goals; COV 3 / 0.10 / 0. ESPN HT commentary (scrape_e776e9c4e398) "15 shots ... to the visitors' three". "FIRST HALF" stamp correct.
- **Beat 1, second half 0-1, xG 0.80 v 1.08, 0.79 pen:** recount: MAN 2nd half 9 shots, 0.80 xG, 0 goals; COV 7, 1.08, 1 goal (Rudoni 53', Penalty, 0.79 xG). Matches derived.json.
- **Beat 2, 3-0 by minute 30 / Lammens 6 saves:** goals 8', 10', 30' (ESPN header, shot map); ESPN match page Team Stats "6 Saves 8" and Match Leaders "S. Lammens ... 6". Whole-match saves; the line does not claim they were all after the break.
- **Beat 3, Fernandes 1 goal, 2 assists, 5 shots, 3 on target, involved in all three:** ESPN commentary "Fernandes assisting both" (Cunha's two) + his 30' goal; shot map: 5 shots (Goal, 2 Saved, 2 Off Target). Labelled "Scout's pick" (no ratings on the web path).
- **Beat 4, Coventry big chances 0, goal a penalty at 53':** ESPN match page "4 Big Chances Created 0"; "Jack Rudoni - 53' Pen".
- **Beat 5, still 18th:** BBC (scrape_66aead5b235f) "Manchester United 18th", "one point behind Ipswich in 17th"; ESPN table MUN 11 pts, Ipswich 12. trends t3 (strong).
- Caveats respected: no post/woodwork count, no delay minutes in reel or caption, Coventry's position not stated (14th only if used), half splits from the shot map only, nothing from `rejected`. 2 talking points used (t1, t3).

## Hook
- Spoken: "Eleven league games, no win. Then fifteen shots to three." (10 words, max 10). First number at 0.05 s; "...no win." ends at 2.16 s (silencedetect), within payoff_within_s 3; the 15-3 contrast completes at 4.42 s.
- Frame 0 is the full kinetic cover (11 PL GAMES / NO WIN. THEN: / 15 V 3 SHOTS / FIRST HALF stamp). Words land as spoken; all lines fit.

## Watched it (review_a.jpg, review_b.jpg, frame0.jpg)
- No clipped or overlapping text after the name fix; subtitles in sync with card topics; no empty cards beyond ~0.3 s transitions.
- Emotions: excited/smug hook, shocked->disappointed on the second-half card, excited on the question and Fernandes, laughing (with tear) then smug on the Coventry jab, happy/smug outro.

## Tone and banter
- `result_context.banter` false, favourite won: no rival-loss banter beat; the laughing beat is a wind-up at the opponent's numbers (0 big chances, goal from the spot), allowed by banter.tone.applies_to.
- 3 jabs, each with a number: "Coventry won it one-nil" (self-aware, 2nd half 0-1), Coventry 0 big chances, "Still eighteenth, mind" (self-aware). No swearing, no fan-protest or injury content, no red-line issues.
- Share CTA spoken in the outro ("Send this to the mate who says United go down.") and as the caption's last line before hashtags.

## Trends
- trends.json exists; fan_buzz.status records the Reddit attempt (404s). No fan-opinion lines in reel or caption.

## Specs
- 1080x1920 H.264 30 fps, AAC 44.1 kHz; duration 33.47 s (target 28-35, max 40); 6 beats (5-8), longest beat 6.29 s (max 8); 72 spoken words (max 110); integrated loudness -14.8 LUFS.
- Voice: IndexTTS 2.5 with assets/voice/scout_reference.wav.

## Caption
- First line "11 league games winless, then 15-3. Turning point? 🦍" = 8 words with the debate question. 9 hashtags (6-10). All claims sourced (ESPN shot map, ESPN/PA, BBC Sport/Opta xG 2.21 v 1.18, shot-map penalty 0.79, tables).

## Notes (not blocking)
- Beat 1 "Coventry won it one-nil" is about the second half only; the card kicker "SECOND HALF · 46'–90'" makes the scope clear.
- Beat 2 uses a mixed row (United goals by 30' v Lammens saves), the same pattern as the Newcastle reel's question card.
