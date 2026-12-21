# Review: manchester-united-arsenal-2026-12-20

Final: PASS (round 2). Round 1 FIX items 1-3 applied by scriptwriter/producer: beat 5 now disappointed, no jab, neutral share line, caption last line matches, accent highlight works. Re-rendered 36.8 s, -14.8 LUFS, 1080x1920 H.264+AAC; sheets review_a/review_b show no clipped text. Removed the 'six points clear' claim from card (not needed). Remaining concerns: share line is a neutral judgement call; 'Four of 34' is BBC's own phrasing and may include this season's United; Reddit unreachable (no fan claims made); best player is Scout's pick (no ratings).

Round 1: FIX

Facts checked and OK: 4 of 34 (BBC scrape_2652ddf5ea40, Sky scrape_0ba37bde6ec7), shots 16/11, box touches 30/26, xG 2.54/1.09, 6 SOT each (insights/BBC), Tzolis 0.03 and Hincapie 0.07, United 0.79 pen and 0.47, Fernandes 5 shots / 4 on target / 2 goals (shots_espn.json), Arsenal single shot 61' 0.02 xG, six-game run (data/form/360.json: LLDWLL, 1W 1D 4L, matches card). Specs: 1080x1920 H.264+AAC, 35.1 s, -14.8 LUFS. Hook payoff spoken at ~1.8 s, 9 words, shown on first frame.

FIX list
1. Beat 5 (Arsenal one shot, smug): favourite_lost is true, so no banter (config/teams.json banter, reviewer check 5). "Send this to the Arsenal fan who watched through their fingers" and the smug wind-up at the winner break that rule. Change: emotion to disappointed, drop the jab, keep the number ("Arsenal had one shot after fifty-two minutes. United still lost.") and use a neutral share line not aimed at a rival or a United fan ("Send this to anyone who still thinks United are fine.").
2. caption.txt last line before hashtags must match the new share line (currently the Arsenal-fan jab).
3. Beat 0 card: accent "*4 OF 34*" did not highlight (per-word accent regex); use "*4* *OF* *34*". (Producer already fixed before render; confirm.)
