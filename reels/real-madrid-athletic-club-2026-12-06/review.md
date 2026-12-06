PASS

Reviewer, 2026-12-06, round 2 (round 1 = FIX, 1 item, fixed). Athletic Club 1-1 Real Madrid, LaLiga, 2026-12-06 (ESPN 401882785).

Render: out/reel.mp4, 1080x1920, H.264 + AAC, 34.2 s (target 28-35, max 40), 6 beats (5-8), 59 spoken words (max 110), -14.8 LUFS integrated. Voice: IndexTTS 2.5 (Echo reference voice), not the offline fallback.

## Round 1 FIX (resolved)
1. Beat 5 said "Barça still eight clear", which implies the gap was eight before the match; no source says that. Changed to "Barça now eight clear" (trends.json t1: 45 v 37 after this match, both 16 games). Re-voiced, re-mixed and re-rendered.

## 1. Facts (checked against the raw cached pages)
- Hook "Ten-man Madrid won sixty-five duels. Athletic: thirty-six." Card "10 MEN WON / 65 DUELS / ATHLETIC: 36". Source: data/research/scrape_0d3eda613959.json, ESPN Team Stats "36 | Duels Won | 65". Athletic is the left/home column, which you can confirm from Shots on Goal "3 (33%)" on the Madrid side and Fouls 27/8. insights.json surprise_stat 65-36. The red card came at 33' (BBC line-ups "Red Card at 33 minutes", scrape_d46fd4bde014.json). "Ten-man" is the ESPN/PA recap's own wording ("10-man Real Madrid").
- Beat 1 "After the red card: fourteen Athletic shots." Card 4→14 shots, 0.16→0.94 xG, 1→6 corner shots. I recounted these myself from shots_espn.json (minute ≤33 v >33): 4 / 0.16 / 1 and 14 / 0.94 / 6. They match insights.json tactical_change and derived.json.
- Beat 2 "Huijsen: one goal. Courtois: four saves." Huijsen: shot map 56' Goal, xG 0.14, From Corner. Courtois: ESPN player stats GK row GA 1, SV 4, SOGA 5 (scrape_dbb3e0c33aa9.json), and match-page Match Leaders "4 SV, 5 SOGA". Card sub "faced 5 on target" matches.
- Beat 3 "Athletic fouled twenty-seven times." Card: Madrid 8, Athletic 6 yellow cards. BBC Opta "Fouls committed Athletic Club 27 Real Madrid 8" and "Total yellow cards Athletic Club 6 Real Madrid 2". ESPN agrees, 27/8.
- Beat 4, worst (Scout's pick), Iñaki Williams: ESPN player stats Athletic forwards row 3 (N. Williams, Berenguer, I. Williams) gives TCH 18, SHOT 1, xG 0.07. In the BBC line-ups he is "I. Williams(c), Captain", "Striker", with no substitution, so "90+" is correct. No player ratings exist (web path), so the card is labelled "SCOUT'S PICK".
- Beat 5 "Barça now eight clear": ESPN LaLiga table (Barcelona 16 GP 45 pts, Real Madrid 16 GP 37 pts), and ESPN/PA recap "eight points behind leaders Barcelona". trends.json t1 is strength medium.
- Caption: every number checked (65/36, red 33' after VAR, 14 shots, 0.94 xG, 6 from corners, Laporte 51' header from a corner, Huijsen 56', Courtois 4 saves, fouls 27/8, 37 pts, 8 behind, 16 games). Names are spelled as in the data (Huijsen, Courtois, Iñaki Williams, Tchouaméni).
- Club-leaning papers: none used. No grades are used.

## 2. Watch it (review_a.jpg, review_b.jpg, frame 0, probes)
- Frame 0 (the cover) shows the whole kinetic card "10 MEN WON / 65 DUELS / ATHLETIC: 36 / BULLIED THEM" on the blue LALIGA theme. It shows no xG and no decimal.
- The kinetic words slam in as they are spoken. The stamp slams in at about 4.5 s and briefly overlaps "36", then settles. This is the same behaviour as the passed psg-toulouse reel, and not blocking.
- No clipped text or empty cards. The captions follow each card. Emotions: excited hook, shocked at the red, neutral→smug on the question, laughing→smug on the fouls jab, disappointed→smug on the worst pick, happy→smug outro.

## 3. Hook
8 words (max 10). Both clubs get the same whole-number measure (duels), number first. The paradox is spoken: the side down to ten men won almost double the duels. "Sixty-five" lands at about 2 s, inside 3 s. No xG or decimal is spoken or on the cover, which follows the 2026-12-06 learning.

## 4/5. Tone and banter
- result_context.banter is false (draw, favourite did not lose, no rival lost), so there is no banter beat and none is required.
- Wind-up jabs, each with a number behind it: "BULLIED THEM" (65 v 36 duels), "Ha! fouled twenty-seven times. Against ten men." (27 v 8), the Iñaki Williams pick (18 touches in 90+ minutes), and the share line at Barça fans (8 points, t1). That is 3-4 light jabs, all about football.
- Red lines are clear: no tragedy, no personal, national or private-life content, no injuries, no swearing. The Tchouaméni red is stated as a fact only.

## 6. Trends
trends.json exists, and the Reddit step ran (match + club, both 404, recorded in fan_buzz.status/notes). Only t1 (medium) is used. Nothing from `rejected` is used: no "six-point lead", no contracts, no VAR fan reaction. There are no fan-opinion lines, because fan_buzz is empty. reel_angle.source talking_point is recorded.

## 7. Specs and motion
1080x1920, H.264 + AAC, 34.2 s (≤ 35 s target, ≤ 40 max), 6 beats, -14.8 LUFS. The hook is a kinetic card and all its words fit. The share line ("Send this to the Barça fan already celebrating.") is in the outro and is the caption's last line before the hashtags.

## 8. Caption
caption.txt is present. Line 1 is the hook (6 words) plus the debate question. The insight lines are all sourced. Then the question, then the share line, then 9 hashtags (allowed 6-10). No unsupported claims.

## Notes (not blocking)
- The two-name question starts at 9.46 s. Learnings ask for about 8 s. Beat 0 runs 5.0 s for 8 words because the voice reads slowly. Each name still gets its spoken number within about 2 s of the question.
- The Huijsen/Courtois compare card puts goals against saves. This is the same apples-to-oranges pattern as Torres/Safonov. The numbers are true.
