# Review: paris-saint-germain-aston-villa-2026-12-08 (round 1)

FIX

1. **Beat 4 (Suzuki stat card), render:** the count-up shows **"0 on target faced"** at full opacity for about 0.3-0.5 s (about 21.6-22.0 s, and in review_a/review_b), next to "SUZUKI SAVES: 0". That is a false number on screen, and anyone who pauses there sees "0 faced, 0 saves" while the voice says one. Change: no count-up for this card. Render `value` "1" from the first frame of the beat (start the counter at the final value, or turn off the count animation when value <= 1), then re-render.
2. **Beat 0 (kinetic hook = cover), render:** when it comes to rest, the "BRILLIANT POINT" stamp covers the lower part of the "ON TARGET" line. You can see this on frame 0 (the cover) and from about 4.4 s. Change: move the stamp down (about 40-60 px at 1080 wide) or shrink it, so it sits under "ON TARGET" without touching the letters. Keep the slam-in. Check frame 0 again after the re-render.

## Checked and OK
- **Facts (cached raw pages opened):**
  - Shots on target 7 v 1: scrape_4d07a1ddd352 "7Shots on Goal1", and the ESPN match page 7 (35%) v 1 (8%).
  - Shot map: AVL 6 saved + 1 goal, PSG 1 goal.
  - xG 1.82 v 1.72 and big chances created 3 v 2: ESPN match page Team Stats and team-stats page.
  - Saves 0 v 6, and Safonov SV 6 / SOGA 7: scrape_9b7fc45b6435.
  - Suzuki GA 1 / SV 0 / SOGA 1.
  - Pacho SHOT 1, G 1, SOG 1.
  - Villa 20 shots.
  - Ferran Torres: TCH 4, xG 0.50, SOG 0, SHOT 1. The shot-map entry at 82' (0.50, Off Target) is the biggest xG of the match. "Wide" matches the ESPN commentary at 83' ("fires wide of the left-hand post"). He came on at half-time.
  - Luis Enrique "It's a brilliant point": found verbatim on the psg.fr reactions page (scrape_399d484695a6).
  - "Still unbeaten in this Champions League": PSG 6-4-2-0, 14 pts, 3rd (ESPN table), "4-2-0, 14 PTS", and psg.fr report "maintaining their unbeaten record in the competition this season" (scrape_fc1f4d6d2e3c). It is talking point t2 (strong).
  - The 2003 shot-on-target "record" and the "15-match unbeaten" line are rejected claims, and neither is used.
- **Hook:** 9 words, and the payoff ("seven on target... PSG: one") is spoken by about 2.8 s (voice.wav silence gaps). Frame 0 shows the whole payoff card.
- **Tone:** the Torres anger is a self-aware dig, backed by numbers. The Suzuki jab and the robbery CTA are about football only. No red lines crossed. No swearing.
- **Banter:** banter is false (draw), and there is no rival-loss banter beat claimed.
- **Trends:** trends.json exists, and the Reddit attempt is logged (RSS 404). No fan-buzz claims. The "unbeaten" line comes from t2. The robbery angle is the reel_angle fan question.
- **Specs:**
  - Video: 1080x1920, H.264 + AAC.
  - Length: 35.3 s, which is within the 40 s max.
  - Beats: 6, the longest 6.6 s.
  - Spoken words: 73.
  - Loudness: -14.7 LUFS.
  - Spoken decimals: none.
- **Share CTA:** in the outro and as the caption's last line before the hashtags.
- **Caption:**
  - The first line is the hook plus the debate question.
  - 9 hashtags.
  - Every number checks out: 41 v 21 box touches, 12 shots before the equaliser with none on target, xG, big chances, 4-2-0, 3rd on 14.
