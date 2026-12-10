PASS

# Review: real-madrid-arsenal-2026-12-09 (Arsenal 2-4 Real Madrid, UCL)

Reviewer, 2026-12-10, round 2 (final round). Round 1 was FIX (3 items: beat-0 stamp over "NO WIN", beat-1 Konsa reason not on screen, outro/reel too long). All three are fixed and nothing regressed.

Checked on the new out/reel.mp4 with fresh out/review_a.jpg, out/review_b.jpg, decoded frame 0 (out/review_f0.jpg) and full-res frames at 5.2, 8.5 and 31 s (out/review_t5.2.jpg, review_t8.5.jpg, review_t31.jpg).

## Round-1 fixes
1. **Beat 0 stamp** — `stamp_dy: 70`. On frame 0 and at 5.2 s the "LOVELY SHOOTING" stamp sits fully below "6 GAMES, NO WIN"; no letters covered. Frame 0 shows kicker, full payoff and stamp. Fixed.
2. **Beat 1 compare** — new middle row "GOAL 3: ONE V ONE — WON / BEATEN" renders cleanly between GOALS and SUBBED OFF AT (8.5 s frame); sub removed; source "ESPN player stats · ESPN line-ups · BBC Sport · The Guardian" wraps to two lines, no clipping. Verified:
   - Goal 3 is Mbappé's 19' goal (shots_espn.json RMA goals 2', 4', 19', 45+3'; Mbappé scored 2' and 19').
   - Guardian scrape_9ad2cf2168f3: "the manner of their third goal was risibly easy ... Mbappé found himself chasing over halfway for the ball with only Konsa for company ... he sent Konsa off towards Holloway Road".
   - BBC scrape_e099df2b1a0f: "Ezri Konsa: Lost the physical battle with Mbappe and was left on the floor as the striker rolled in Madrid's third. Replaced at half-time. 4"; Upson "You don't leave your centre back, Ezri Konsa, one v one with Kylian Mbappe"; report "held off Ezri Konsa, produced a piece of skill that left the defender on the floor".
   - insights.json (Konsa entry) carries the same "beaten one v one for the third" with these sources. Fixed.
3. **Outro** — say is now "Mbappé or Konsa? Send this to the Arsenal fan still counting those seventeen shots." (only this line re-voiced; other IndexTTS lines cached). Sub removed, source "ESPN team stats" (17 shots). Beat 5 runs 26.22-32.28 = 6.06 s. Fixed.

## Timing and specs
- Beat lengths (timing.json): 5.34, 4.72, 5.41, 4.31, 4.79, 6.06 s — all ≤ 8 s.
- Duration 33.50 s: inside the 28-35 s target, under the 40 s max. 6 beats (5-8). 64 spoken words (≤ 110).
- 1080x1920, H.264 30 fps + AAC 44.1 kHz stereo; integrated loudness −14.5 LUFS.

## Regression checks
- Hook unchanged (10 words, beat 0 audio not re-synthesised): "to eleven" captioned by ~3.0 s, payoff on the cover. Pass.
- Kinetic words land as spoken, no clipped line; no blank or empty cards; captions in sync with card topics across both sheets (the ~26 s gap tile in review_b is the 0.32 s beat transition).
- Banter: 3 number-backed jabs (stamp / 17 shots; "ten shots. Zero on target"; share line "still counting those seventeen shots"). Laughing presenter on the banter beat. Favourite won, so banter allowed. No red lines; Konsa judged on on-pitch numbers only.
- Share line in the outro say and as the caption's last line before hashtags.
- Caption unchanged and still consistent: "Konsa was beaten one v one for the third and replaced at half-time (BBC Sport, ESPN)" matches the new row; "6 wins from 6, top of the table" now lives only in the caption and is verified (ESPN table, BBC). No unsupported claims; 9 hashtags.
- All other facts as verified in round 1 (17 v 11 shots, six without a win recounted in data/form/359.json, first 7 shots 4 goals 1.04 xG, 10 second-half shots 0 on target, Mbappé 2 G / 3 of 5 SOG / 0.83 xG, Raya denied the hat-trick, Konsa off at half-time).

## Note (not blocking)
- The two-name question starts at 5.7 s (learnings target about 5 s), same as round 1.
