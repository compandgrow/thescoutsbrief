PASS

Reviewer, 2026-12-03. Reel: real-madrid-real-sociedad-2026-12-02 (format v6). Fix rounds: 0. The producer trimmed and changed the layout before the review (see below).

## Facts (all checked against raw cached files)
- Hook: 0-0 at half-time, then 4. The goals at 51', 65', 71' and 76' are in the ESPN header (data/research/scrape_6a2876f000a4.json). Bellingham was suspended (BBC report, scrape_72405d3ca0b9.json; ESPN recap, scrape_dbae92f40194.json; trends t1, medium).
- Beat 1: Sociedad's best chance was 0.06 xG. In shots_espn.json, the highest RSO shot is P. Marín 49' at 0.06, and every other RSO shot is at or below that. Güler's free kick (71') was 0.07 xG, the lowest-xG of Madrid's goals (Camavinga 0.66, Rüdiger 0.23, Vinícius 0.12). RSO total 0.25 xG (ESPN Team Stats) from 8 shots (BBC 8 / 16). "Madrid's cheapest goal beat it" is correct.
- Beat 2 compare: from the ESPN player stats table (scrape_b764df11b9a4.json), Güler has G 1, A 2, SHOT 1 and Vinícius has G 1, A 0, SHOT 4. Match.
- Beat 3 banter: four defeats in a row, all competitions. data/form/89.json, recounted: L 0-4 RMA (H), L 2-4 Sevilla (H), L 1-2 Crystal Palace (A, UEL), L 2-3 Racing (A), then W 1-0 Rayo. That is 4 L. Eight conceded in the last 2 home games: 4 + 4 = 8. This is trends t2 (strong), and BBC form guide agrees.
- Beat 4 player (Scout's pick, no ratings claimed): Güler 1 goal, 2 assists, xA 0.48. 0.48 is the top xA on the pitch: next are Diomande 0.23 and Valverde 0.19, and the RSO maximum is 0.07. Names are spelled as in the data.
- Outro question: Güler or Vinícius. Pill RSO 0–4 RMA · LALIGA.
- No club-leaning papers were used. No title-gap claim and nothing from `rejected`.

## Watch it (review_a.jpg, review_b.jpg, frame 0)
- Frame 0 (cover) shows "HALF-TIME 0-0 / THEN 4 / NO BELLINGHAM" in full.
- No clipped or overlapping text. Producer fixes: on the player card, 4 stats became 3 (the presenter's head covered the xA and big-chances row), and on the banter card the "FULL TIME L" stamp was removed (it overlapped the sub line and the head).
- Captions match the card topics. Emotions: excited on the hook, smug to laughing on beat 1, neutral to smug on the compare, laughing to smug on the banter, excited on the pick, happy on the outro.

## Hook
"Nil-nil at half-time. Then four. And no Bellingham." That is 8 words (limit 10). "four" is spoken at about 2.2 s (limit 3 s).

## Tone / banter
`result_context.banter` is false. Real Sociedad is an opponent of a favourite, so it gets light wind-ups under `banter.tone`, about football numbers only. There are 2 jabs (the best chance of 0.06 xG, and four defeats with 8 conceded at home), each backed by data. No red lines crossed. Nothing aimed at Bellingham.

## Trends
trends.json exists. `fan_buzz.status` shows that the Reddit step was attempted and failed with a 404. No fan claims are made in the reel. t1 and t2 are used with their stated scope.

## Specs
- 1080x1920, H.264 + AAC.
- Duration 36.57 s. That is inside the max of 40 but above the target of 28-35.
- 6 beats (limit 5-8), each 8 s or less.
- Loudness -14.7 LUFS.
- Voice: IndexTTS.

## Caption
Every number is in the data: 51'/65'/71'/76', xG 1.74 to 0.25, 0.06, 0.07, 1 goal / 2 assists / 0.48 xA, 1 goal / 4 shots, and four in a row. The debate question is there, with 9 hashtags.

## Note (not blocking)
At 36.6 s, the reel runs about 1.6 s over the target range.
