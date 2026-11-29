PASS

Reviewer, 2026-11-29. Reel: alaves-real-madrid-2026-11-28 (Real Madrid 1-2 Alavés, LaLiga). Format v5.

## Specs
- out/reel.mp4: 1080x1920, H.264 + AAC, 38.8 s (max 40; above the 28-35 s target), 7 beats (5-8), 75 spoken words (max 110), integrated loudness -14.5 LUFS.
- Voice: IndexTTS 2.5 (Echo reference voice).
- Producer changes before the final render. No template or presenter code was changed.
  - The first voice pass ran 40.77 s, over the 40 s max. The script was trimmed per scriptwriter.md:
    - hook "Forget the dive. Alavés scored with both shots on target." became "Alavés: two on target, two goals. Forget the dive.", so the payoff now comes first.
    - beat 2 lost "already" and "So who cost Madrid:".
    - beat 5 "touches in their box" became "box touches".
    - The emote and slam times on beats 2 and 5 were moved to match.
  - Beat 2 card: the unit "BELLINGHAM SENT OFF" wrapped, and the sub "Huijsen's mistake: 22'" sat behind the presenter's head. The card is now unit "RED CARD" with the label "Bellingham · Madrid 1–2 down", and the sub was removed.
  - Beat 4 player card: the 4-stat grid's second row ("big chance saves", part of "goals prevented") was hidden behind the presenter. The card now shows 3 stats in a single row (saves 6, on target faced 7, goals prevented +0.61). "Big chance saves" was never spoken.

## Facts (checked against raw files myself)
- Alavés 2 shots on target, 2 goals: BBC Opta in scrape_449ca86cb309 ("Shots on target Real Madrid 7 Alavés 2"), plus the live text "two shots on goal, but both ended up in the back of the net". Score 1-2. OK.
- Opener 0.12 xG at 22': shots_espn.json shot n=6, T. Martínez, 22', Goal, xg 0.12. That it came from Huijsen's mistake is in the BBC report ("pouncing on a poor pass from Dean Huijsen in the 22nd minute"). The wording "Huijsen's mistake" follows the trends.json note. OK.
- Bellingham red at 88' with Madrid 1-2 down:
  - BBC live text: "second yellow card for diving".
  - Guardian (scrape_5e73ad5219e5): "second yellow card in the 88th minute for simulation".
  - Mbappé's goal came at 69' (shot n=23), so the score was 1-2 at 88'.
  - This is t1, strength strong. OK.
- 10-game winning run in all competitions ended, and first home defeat of the season: Guardian ("their 10-game winning run in all competitions ending with their first home defeat"), plus ESPN and BBC per trends.json t2 (strong). The scope "all competitions" is spoken and shown on the card. OK.
- Sivera: ESPN player stats (scrape_7cc1ae812599), goalkeeper row "GA 1 | SV 6 | SOGA 7 | xGC 2.01 | xGOTC 1.61 | GP 0.61 | BCS 1". The 6 saves, 7 on target faced and +0.61 goals prevented match. He is labelled "Scout's pick", since there are no official ratings. OK.
- 75 box touches, 41 crosses, 1 goal: BBC Opta ("Total touches inside the opposition box Real Madrid 75", "Total crosses Real Madrid 41"). OK.
- Names (Bellingham, Huijsen, Sivera, Alavés) are spelled as in the data.

## Watch (probe.jpg, review_a.jpg, review_b.jpg, frame0.jpg)
- Frame 0 (the cover) shows the full hook card "ALAVÉS: 2 ON TARGET / 2 GOALS". It is not blank.
- No card text sits behind the presenter in any probe frame or sheet frame. The beat 2 card and the 3-stat Sivera row both clear the presenter's head. Nothing is clipped, no card is empty, and the captions match each card's topic.
- Emotions fit each beat: shocked on the hook, disappointed on beats 1-3, happy on Sivera, angry and then disappointed on the box-touches stat, happy on the outro.

## Hook and v5 slots
- The payoff ("two on target, two goals") is fully spoken by about 2.95 s (silence detection on voice.wav), within the 3 s limit. The hook has 9 words (max 10), and the payoff is on the cover.
- Beat 1 (proof) runs 4.7 s (max 6). It is one sentence on one card row, and it gives the reason (the 0.12 xG opener from an error), not a re-count.
- The two-name question (beat 2) starts at 9.6 s (needed by 10 s). It is repeated in the outro and in the caption's first line.

## Tone, banter, trends
- result_context: favourite_lost = true and banter = false. There is no banter beat, no laughing presenter, and no jab at Alavés or rival-style mockery of Madrid.
- The only Madrid dig is the self-aware "Even I can't defend that." It comes after 75 box touches, 41 crosses and 1 goal (self_aware_material), so a number backs it.
- Bellingham: "Forget the dive" and the 88' red refer only to the on-pitch event (second yellow for simulation, confirmed by BBC, ESPN and the Guardian). There is nothing about his character, private life or nationality.
- No swearing and no red lines crossed. Anger is aimed at Madrid's finishing numbers only.
- trends.json exists, and the Reddit step was attempted (RSS 404 for match and club, recorded in fan_buzz.note). The reel makes no fan-opinion claims. The trend claims used are t1 and t2, both strong, which is within the limit of 2.
- Caption: every number matches the checks above.
  - "2.01 xG" and "24 shots" are in insights.json team_story (ESPN/BBC).
  - The first line carries the debate question.
  - It has 9 hashtags (6-10).
  - There are no unsupported claims.

## Notes (not blocking)
- At 38.8 s the reel is 3.8 s over the 28-35 s target. If a further trim is wanted, beat 3 ("It ended ten straight wins…", 6.0 s) or beat 5 (6.3 s) is the place.
