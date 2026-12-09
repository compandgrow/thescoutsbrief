# Review: slavia-prague-bayern-munich-2026-12-08 (Bayern 3-5 Slavia Prague, UCL)

**Verdict: PASS** (round 2, final round)

## Round 1 fixes: all done
1. **Wording of "first ever away win".** The voice line now says "Slavia's first Champions League away win" and the stamp says `FIRST UCL AWAY WIN`. Both are in scope of the FC Bayern preview (scrape_7d742fb140ec: "have yet to win an away match in the Champions League. In 12 matches, they've drawn five and lost seven"), BBC (scrape_017fc7661135: "first time Slavia Prague had ever won an away match in the Champions League") and ESPN commentary (scrape_ecd3a7839d73: "first ever away win in the competition"). The caption says "first ever Champions League away win", which is also in scope.
2. **Hook payoff timing.** I ran silencedetect on audio/voice.wav because timing.json has no word times:
   - "Twenty-three shots," runs 0.05-1.15 s.
   - "lost five-three." runs 1.43-2.57 s, so the verdict is fully spoken by 2.57 s. That is under `payoff_within_s` 3.
   - The line is 10 words, which is the `max_words` limit.
   - Kinetic `word_at` puts LOST at 1.4 s and 5-3 at 1.85 s, in step with the voice. The 5-3 slam settles in about 0.2 s, and the full-size frames from 1.9 to 2.4 s are clean.
3. **Length.**
   - Beat 4 now runs 6.34 s (22.41-28.75).
   - The longest beat is beat 4 at 6.34 s, and every beat is 8 s or less.
   - The total is 34.80 s, which is inside the 28-35 s target and meets this reel's own "at most 35 s" experiment.

## Fresh checks
- **Facts.** I re-checked every number in say, cards and caption against the cached raw pages:
  - **Shots 23 v 7.** ESPN team stats (scrape_666e7fa42512: "23Shots7") and BBC Opta ("Bayern Munich 23 Slavia Prague 7").
  - **Score 3-5.** ESPN header (scrape_e958e4be3a9e).
  - **xG 1.48 v 0.98.** ESPN "1.48 Expected Goals 0.98" and BBC Opta "1.4803 / 0.9793". "Under one" is correct.
  - **4 of 5 goals under 0.10 xG.** derived.json ESPN shot map: 0.08, 0.07, 0.04, 0.07, plus 0.63.
  - **Jurásek 2 goals, 2 assists.** ESPN player stats, first Slavia defender row: `54 | 2 | 2 | 0.13 | 0.24 | 2 | 3 | 2 | 9 | 5`. ESPN commentary 64': "two goals and two assists today for Jurasek".
  - **Ulreich 5 on target faced, 0 saves, 5 conceded, -2.83 goals prevented.** ESPN GK row: `5 | 0 | 5 | 0.98 | 2.17 | -2.83`. BBC Opta goalkeeper saves: 0 v 6.
  - **"Friday: six saves" and "four days after".** ESPN story scrape_03e54b99a3ec is dated Dec 4 2026, a Friday, and says "named man of the match after making six saves... over Paderborn". The match was Tuesday Dec 8, so 4 days.
  - **63 / 57 W / 6 D / Dec 1997, outside the top five leagues.** These match the FC Bayern preview verbatim. The wording follows the t2 caution and does not say "first home defeat since 1997".
  - **Caption extras.** 71% possession and 48 v 11 touches in the box match ESPN team stats ("48Touches In Opposition Box11") and BBC Opta (71.4%). "16th on 8 points, three below the top eight, trip to Manchester United" matches BBC verbatim (trends t3, strong).
  - **Names and sources.** Player names are spelled as in the data. No club-leaning papers are used. No rejected claims appear (no "six on target", no 40-game run, no "first five at home", no "19 years", no injuries).
- **Frame 0 (cover).** It shows the full kinetic card: "BAYERN SHOTS 23 / LOST 5-3 / SLAVIA 7" with the `FIRST UCL AWAY WIN` stamp and the source line. Nothing is clipped.
- **Sheets.** I made review_a and review_b from the new out/reel.mp4. They show:
  - no clipped or overlapping text once the animations settle, and no empty cards outside the brief build-in frames;
  - captions in sync with each card's topic;
  - emotions that fit each beat: shocked on the hook, disappointed and shocked on the duel, shocked on xG, disappointed on the broken record, angry then smug on the self-dig, happy and smug on the outro.
- **Tone and banter.** A favourite lost, so there is no banter beat and no laughing presenter. The digs are "Over." and the self-aware "Even I can't defend that." Both are aimed at on-pitch numbers. The red lines are respected.
- **Trends.** trends.json exists and logs the Reddit attempt (RSS 404). The reel has no fan-buzz lines. Every trend claim is t1, t2 or t3, and all three are strong.
- **Specs.**
  - 1080x1920, H.264 + AAC, 30 fps.
  - 34.80 s (max 40).
  - 6 beats (5-8 allowed).
  - -14.7 LUFS integrated.
  - About 64 spoken words (max 110).
- **Motion v2, CTA and caption.**
  - The hook uses the kinetic card.
  - The share line ("Send this to the one Slavia fan you know.") is spoken in the outro and is the caption's last line before the hashtags.
  - The caption's first line is "23 shots, lost 5-3." plus the debate question.
  - The caption has 10 hashtags.

## Minor, not blocking
- In beat 0, the third kinetic line "SLAVIA 7" lands at 2.75 s while the voice says "Slavia's first...", so the number 7 is shown but not spoken.
- The `sub` lines on the compare cards (beats 1 and 2) still don't render in the template. This is a template issue to fix later.

Sheets: out/review_a.jpg, out/review_b.jpg, out/review_f0.jpg (cover), out/review_c.jpg (hook 1.9-2.4 s).
