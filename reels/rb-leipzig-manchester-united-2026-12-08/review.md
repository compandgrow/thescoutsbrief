# Review: rb-leipzig-manchester-united-2026-12-08 (Man United 1-1 RB Leipzig, UCL)

**Verdict: PASS** (round 1, reviewer, 2026-12-09)

## Facts (checked in the cached raw pages myself)
- Hook "Leipzig 28 shots, United 8, still 1-1": ESPN team stats `data/research/scrape_d2834ce0df49.json` "8Shots28"; Guardian `scrape_6a9dcc392700.json` "They would finish with 28 to United's eight"; raw ESPN shot map on `scrape_7468d29ad23c.json` parses to 36 shots, 28 RBL / 8 MAN. Score 1-1 confirmed by the ESPN commentary summary.
- Beat 1, Lammens 6 saves from 7 on target: ESPN match page Match Leaders "6 ... S. Lammens ... 7 SOGA, 2.39 xGC"; player stats `scrape_421bdb9dc8a8.json` keeper row "GA 1 | SV 6 | SOGA 7". Raw shot map: 6 RBL Saved + 1 Goal = 7 on target.
- Beat 1, Heaven 0.56 xG, best chance of the night: raw shot map "35 of 36 ... A. Heaven ... 90'+1' 0.56 xG 0.00 xGOT", Off Target. Highest xG of all 36 shots (Leipzig's best was 0.43). Player stats Heaven row "xG 0.56, SOG 0, SHOT 1". "Unmarked" is from the Guardian; "stoppage time" matches the commentary ("second minute of stoppage time") and gets round the 90'+1'/90'+2' disagreement.
- Beat 2, goal on shot 23, Baku 63' 0.03 xG: raw shot map "27 of 36 ... R. Baku 63' 0.03 xG", which is Leipzig's 23rd shot when recounted. ESPN report `scrape_a4418f991628.json` "their 23rd shot of the evening"; Guardian "scoring with their 23rd shot".
- Beat 2, five goals at Leverkusen: `data/form/11420.json` "W 5-4 at Bayer Leverkusen, German Cup, 2026-12-02". Raw ESPN results page `scrape_e2e617b5c334.json` "Bayer Leverkusen 4 - 5 RB Leipzig AET, Wed 2 Dec, German Cup". trends.json t1 is rated strong. "Last week" is right (6 days before).
- Beat 3, double change on 53': ESPN line-ups list Dalot for Shaw 53' and Dorgu for Zirkzee 53'. Shot split recounted from the raw shot map: Leipzig 19 shots / 1.89 xG up to 53', 9 / 0.51 after. This matches derived.json and insights.json. ESPN names Pochettino as coach.
- Beat 4, Mount card: player stats midfield row "TCH 60 | G 1 | xG 0.32 | SOG 2 | SHOT 2 | DINT 14 | DUELW 9", so 1 goal, 2 of 2 on target and 14 defensive interventions are correct. It is labelled "Scout's pick" because there are no ratings.
- Outro and caption: 17th on 8 points, top 24 go through and two games left come from the ESPN report and table (t2, strong). Bayern next in Europe comes from fixtures.json (2027-01-20). Box touches 46 v 18 and 2.39 xG come from ESPN team stats and the match page.
- No United xG figure is used (sources disagree), and no single-outlet or rejected claim is used (no 17-game run, no "first UCL goal in five years").

## Watch (review_a.jpg, review_b.jpg, first frame, full-res frames at 7/13/20/26/33 s)
- The first frame is the cover and shows the full payoff: "LEIPZIG 28 SHOTS / UNITED 8 / STILL 1-1" plus the "LOVELY FINISHING" stamp. No clipping.
- The kinetic words land with the captions, and "twenty-eight" is spoken by about 1 s. The hook is 8 words, inside the 10-word limit and the 3 s window.
- No empty or overlapping cards. Each caption matches the topic of its card. Emotions fit each beat: smug hook, shocked on the Heaven miss, laughing then smug on the jab, happy and excited on the change and the pick.

## Tone and banter
- There are three jabs, each backed by a number: "LOVELY FINISHING" (28 shots, one goal), "Five goals at Leverkusen... twenty-three shots for one", and the share line about the 28 shots. There is no swearing and nothing personal.
- Heaven's "sitter, missed" is about one on-pitch chance (0.56 xG).
- result_context.banter is false (draw), so no banter beat is required, and no red line is touched.

## Trends and fan angle
- trends.json exists, and the Reddit step was attempted (RSS 404, recorded in fan_buzz.status).
- The reel makes no fan-opinion claims. The only trend claims are t1 and t2, both strong.

## Specs
- 1080x1920, H.264 + AAC.
- 36.4 s: inside the 40 s max, but over the 28-35 s target and over the "at most 35 s" this reel's experiment note set itself.
- 6 beats, longest 6.9 s. 64 spoken words. Loudness -14.8 LUFS.
- Share CTA is spoken in the outro and is the caption's last line before the hashtags. 9 hashtags.

## Caption
- The first line has the hook and the debate question.
- Every number in it checks out against the sources above.

## Non-blocking notes
1. The compare and outro cards have `sub` lines that the template does not draw (a known template limitation). Nothing on screen depends on them.
2. The stat card label shows "XG" in capitals instead of "xG". This is cosmetic.
3. "Twenty-three shots for one" could be heard as Leipzig's total. The card ("GOAL CAME ON SHOT NO. 23") makes the meaning clear, so it is accepted.
4. The Leverkusen win was 5-4 after extra time. The card says "won 5-4", which is true.
