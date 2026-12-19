# real-madrid-real-avila-2026-12-17 — 24 h review (38.6 h after posting)
Scores: hook 50.5% skipped · held 6.67s of 32.3s (0.208) · 8.7/1k reach (1 save) · 0 comments · 103 views
vs channel median: hook better (match median 54.6%, v7 52.2%; 115 viewers, so only slightly), held level (match 6.82 s / 0.207; v7 6.82 s / 0.208), value level (0.0/1k median; this reel has the 1 save). Reach 115 is below the match median 135 and the v7 median 109 is level.
Day-1 timeline row (18 Dec): 103 views, reach 114, 0 likes/shares/follows/comments, 1 save; the 38.6-h snapshot is identical, so nothing came after day 1. Follows 0 (timeline; single-post call returned null).
Main reason: the hook held (50.5% skip, a v7 hook under the median), but the reel then lost the average viewer 2.6 s into beat 1, on a spoken xG ("Expected goals: three point four four to two point two one"), the exact thing the rules say never to say aloud. Nothing after 6.67 s was heard by the average viewer, including the second-half turn, the banter, the Scout's pick and the share line.
Viewers left during: beat 1 "Expected goals: three point four four to two point two one." (4.06–8.31 s), about 2.6 s in, in the middle of the decimals.

Context: v7 match reel, Copa del Rey round of 32, Ávila 1-3 Real Madrid (Thu 17 Dec, posted Fri 01:12 UTC, 25 h after full time, standard slot). talking_point angle (t1, "third win in a row", Reddit 404), no banter, favourite won. 32.3 s (under the 35 s cap, a good length), 6 beats. 0 comments, 0 shares, 1 save. Test (j) (beat 1 = a two-name question with numbers) was not run: beat 1 was an xG line, so the reel does not count for it.

What worked:
- The hook "Madrid: six big chances. Ávila: one." (6 words, 3.7 s, a whole number for each club, two clauses) got skip 50.5%, better than the match median 54.6% and the v7 median 52.2%. It follows the hook rule and the rule is holding on a small sample.
- Length: 32.3 s is inside the 28-35 s rule; watch ratio 0.208 is level with the median, but only because the average viewer left early, not because the length held people.
- It got the reel's one save (8.7/1k, versus 0.0 median), on a reel that told a clear "dominated, but not a scare?" story.

What should have worked:
- Beat 1 should have kept the hook's question open with a whole-number second surprise or a two-name question, not a decimal: "Ávila's keeper or Lunin? Fifteen shots for Ávila. One own goal." was available (insights.json: Ávila 15 shots, 6 on target v Madrid 26 and 9; Lunin's own goal is Ávila's goal). Or the paradox the hook sets up: "Madrid: forty-six touches in the box. Ávila: eighteen." (team_story, ESPN/BBC), with 3.44 v 2.21 xG left on the card only.
- Rewritten hook (same, it worked): spoken "Madrid: six big chances. Ávila: one." Card "MADRID *6* / ÁVILA 1" and a stamp "3 WINS IN A ROW" (t1 numbers: wins_in_a_row 3, goals_for_last_3 12).
- Beat 1 rewrite (8 words, no decimal): "Ávila had fifteen shots. Madrid, nine on target." Card: "SHOTS 15 v 26 · ON TARGET 6 v 9" (insights.json team_story possession row). That keeps the "was it a scare?" question open instead of reading out the xG.

Test next time: never put an xG, or any decimal, in the spoken script: say a whole-number count (shots, touches in the box, big chances) and keep the decimal for the card; check the script for the word "point" before rendering.
