PASS

Reviewer, 2026-12-05, round 1 (no FIX rounds). Toulouse 0-2 PSG, Ligue 1, 2026-12-04 (ESPN 401876378).

Render: out/reel.mp4, 1080x1920, H.264 + AAC, 37.4 s (max 40; above the 28-35 s target), 6 beats (5-8), 79 spoken words (max 110), -14.9 LUFS integrated. Voice: IndexTTS 2.5 (Echo reference voice), not the offline fallback.
Producer layout fix before the full render: beat 4 player card had 4 stats; the 2nd stat row sat behind the presenter's head (the "0 goals" tile was hidden). Cut to 3 stats in one row (red card 64', shots 4, goals 0, the three numbers that are spoken); xG 0.41 removed from the card only.

## 1. Facts (checked against the cached source pages, not only insights.json)
- "Tenth straight league win" (beat 0, card "10 IN A ROW", caption): psg.fr report data/research/scrape_1b1a37a15a42.json, title "Dix à la suite pour Paris, victorieux à Toulouse !", intro "le dixième succès de rang des Rouge et Bleu dans l'élite", end "une dixième victoire consécutive convaincante en championnat". Official source, so one source is enough. Consistent with data/form/160.json (last 4 Ligue 1 results before this game all W: Le Havre, Troyes, Nice, Lorient) and the ESPN record 10-2-1. trends.json t1, strength strong.
- "With ten men" / Mayulu 64' = RED CARD, not a goal: psg.fr "l'expulsion de Senny Mayulu allait donner encore un peu plus d'espoir ... (64e)". The ESPN header line "Senny Mayulu - 64'" (scrape_072b6c397fbe.json) sits under the goal events, but the score is 2, the shot map has no 64' shot, and ESPN player stats give Mayulu G 0. The reel never says he scored: beat 3 "sent off", beat 4 "no goal, then a red card", card "red card 64'". The reason for the red is in no source, and the reel does not describe it.
- Shot/xG split before/after the red (beats 1 and 3), recounted from the raw ESPN shot map in scrape_072b6c397fbe.json (outcome label comes before each "N of 27"; shots_espn.json matches it on all 27):
  - Toulouse 0'-63': #4 Tapé 8' 0.04 Saved, #6 Tengstedt 11' 0.01 Off, #18 Tapé 52' 0.04 Off = 3 shots, 0.09 xG, 1 on target. Matches "3 shots, worth 0.09 xG, 1 on target".
  - Toulouse 64'-FT: #21 Tengstedt 69' 0.40 Saved, #22 Oppong 72' 0.13 Off, #23 Diallo 77' 0.03 Blocked, #25 Azizi 84' 0.05 Blocked, #27 Cásseres Jr. 90'+4' 0.01 Blocked = 5 shots, 0.62 xG, 1 on target. Matches the 3/5, 0.09/0.62, 1/1 card.
  - Totals agree with ESPN team stats: 8 Toulouse shots, 2 on goal, 0.71 xG summed vs ESPN 0.72 (rounding; totals are not shown in the reel).
  - "The big one" / "the match's best chance": Tengstedt 69' 0.40 xG, the highest-xG shot in the match (own goal has no xG). psg.fr confirms Safonov won the duel with Tengstedt (69e).
- Torres "one shot, one goal": ESPN player stats (scrape_f92e2107ddb5.json) F. Torres G 1, SHOT 1, SOG 1; shot map #10 30' Goal.
- Safonov "saved the biggest chance" / BIG CHANCE SAVES 1: ESPN Safonov SV 2, BCS 1; shot map #21 Saved.
- Mayulu "four shots, no goal": ESPN player stats S. Mayulu SHOT 4, G 0, xG 0.41 (shot map 0.05+0.04+0.26+0.06).
- "Nine points clear" (outro) and caption "32 points from 13 games, nine clear of Paris FC, who have a game in hand": ESPN table in scrape_072b6c397fbe.json, PSG 13 GP 32 pts, Paris FC 12 GP 23 pts. trends.json t2, strength medium.
- Caption extras: McKenzie own goal 15' (shot map #7 "Own Goal"; psg.fr "(0-1, 15e)"), Torres 30' (psg.fr "(0-2, 30e)"). Names are spelled as in the data. Every card has a source.

## 2. Watch it (review_a.jpg, review_b.jpg, hook frames, probes on every beat)
- Frame 0 (cover) shows the whole kinetic card "10 IN A ROW / WITH 10 MEN / STILL WON". The words land as they are spoken. The stamp overlaps line 2 for a few frames as it slams in at about 3.5 s, then settles below it.
- No clipped text, no empty cards. The captions follow each card's topic. Emotions: excited hook, smug/laughing on beat 1, shocked at the red, disappointed then angry (steam) on Mayulu, happy outro.

## 3. Hook
8 words ("PSG's tenth straight league win. With ten men."), which is within 10. The payoff is spoken within about 1 s, and the beat ends at 3.67 s.

## 4/5. Tone and banter
- result_context.banter is false (PSG won, and no rival lost), so no banter beat is needed and none was added.
- Wind-up jabs, each backed by a number: Toulouse "managed three shots" 11 v 11; a self-aware dig at our own Mayulu (4 shots, 0 goals, red card: "Even I can't spin that"), aimed at the numbers only; the Paris FC share line, backed by the nine-point gap.
- Red lines are clear: no tragedy, no personal, national or private-life content, no swearing, and Diallo's 78' injury is not mentioned.

## 6. Trends
trends.json exists. The Reddit step was attempted (`reddit.py match` and `club` returned 404, recorded in notes). Only t1 (strong) and t2 (medium) are used. Nothing from `rejected` is used: no man of the match, no 59' chance, no "seven unbeaten". There are no fan-opinion lines, because fan_buzz is empty.

## 7. Specs and motion
1080x1920, H.264 + AAC, 37.4 s (max 40), 6 beats, -14.9 LUFS. The hook is a kinetic card and all its words fit. The share line is in the outro and is the caption's last line before the hashtags.

## 8. Caption
caption.txt is present. Line 1 is the hook plus the debate question. The insight lines are all sourced, the question comes next, then the share line and 9 hashtags (allowed range 6-10). No unsupported claims.

## Notes (not blocking)
- At 37.4 s the reel is over the 28-35 s target (learnings.md). Next time, trim beat 2 or the outro.
- The outro says "Nine points clear" aloud without "Paris FC have a game in hand". It is true as stated, and the caption gives the game in hand.
- The Torres v Safonov compare card puts a keeper's "goals 0" against a striker's. The numbers are true, but the comparison is a bit apples-to-oranges.
