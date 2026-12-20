# werder-bremen-bayern-munich-2026-12-18 — 24 h review (38.0 h after posting)
Scores: hook 52% skipped · held 6.0s of 32.0s (0.194) · 0.0/1k reach (0 shares+saves) · 0 comments · 140 views
vs channel median: hook level (match median 54.4%, v7 52.15%; 125 viewers, so within noise), held level (match 6.76 s / 0.205; v7 6.75 s / 0.207; slightly under), value level (0.0/1k median; nothing on either side). Reach 125 is below the match median 133.5 and above the v7 median 112.
Day-1 timeline row (19 Dec): 140 views, reach 125, 0 likes/comments/shares/saves/follows, identical to the 38-h snapshot (the 20 Dec row is the same), so nothing came after day 1. Follows 0 (timeline; the single-post call returned null).
Main reason: the hook was ordinary (52%) and the two-name question in beat 1 ("Gnabry or Hein? Five shots, no goal. Seven saves. Pick one below.") did not hold it: the average viewer left about 2.2 s into beat 1, around "Five shots, no goal", before the "Pick one below" prompt, so nobody was asked to comment. A question about two players who are not the hook's two clubs reset the story instead of continuing it.
Viewers left during: beat 1 "Gnabry or Hein? Five shots, no goal. Seven saves. Pick one below." (3.78–9.21 s), about 2.2 s in, at "Five shots, no goal".

Context: v7 match reel, Bundesliga, Bremen 0-2 Bayern (Fri 18 Dec, posted Sat 01:05 UTC, 25 h after full time, standard slot). data angle (fan_question "Gnabry or Hein?", Reddit 404, so no fan heat), t1 trend "two defeats, eight goals conceded", no banter, favourite won. 32.0 s (inside 28-35 s), 6 beats.

What worked:
- Hook "Bayern: nineteen shots. Bremen: seven." (6 words, 3.5 s, one whole number per club, two clauses): skip 52%, level with v7 (52.15%) and 2.4 points better than the match median (54.4%). The hook rule is holding, not improving.
- Length 32.0 s, whole numbers only, no decimals spoken (the Ávila fix was applied): avg watch 6.0 s is level with the medians, so the xG fix alone did not move holding.
- Beat 1 came at 3.78 s as the rules ask, with a number per name.

What should have worked:
- Beat 1 should have continued the hook's own contrast instead of switching to two players: "Fifty-two touches in Bremen's box. Fourteen for Bremen. Nine shots on target to four." (insights.json team_story, ESPN) is the beat that got moved to beat 2, where nobody was left. The Gnabry or Hein question can then come at about 9.5 s with its "Pick one below".
- Rewritten hook (same, it was fine): spoken "Bayern: nineteen shots. Bremen: seven." Card "SHOTS / BAYERN 19 / BREMEN 7" and the stamp "RUN OVER" kept, but put t1 on the stamp: "2 DEFEATS · 8 CONCEDED" (trends.json t1: defeats 2, goals_conceded 8).
- The paradox was available and never spoken early: Gnabry had five shots (0.90 xG) and no goal in a 19-shot night (shots_espn.json), which is the "Bayern dominated and still only scored two" story in one sentence.

Test next time: when two-name question beat 1 names players outside the hook's contrast (here Gnabry/Hein after a Bayern-v-Bremen hook), put the hook's second measure first in beat 1 and ask the question from beat 2; judge by whether the average viewer reaches the "Pick one below" line (comments above 0).
