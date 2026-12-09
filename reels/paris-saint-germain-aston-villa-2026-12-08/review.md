# Review: paris-saint-germain-aston-villa-2026-12-08 (round 2)

PASS

## Round-1 fixes, checked on the new out/reel.mp4
1. **Beat 4 (Suzuki stat card):** fixed. I looked at frames from 21.4 to 22.3 s at 10 fps (out/review_r2_suzuki.jpg). The value shows "1 on target faced" from the first frame of the card, with no "0" frame at any point. It is the same in review_a and review_b.
2. **Beat 0 (kinetic hook / cover):** fixed. On frame 0 (out/review_first.jpg), the "BRILLIANT POINT" stamp now sits under "ON TARGET" with a clear gap. I looked at frames from 4.5 to 5.4 s (out/review_r2_hook.jpg). The stamp crosses the line only for about 0.1 s while it slams in, and then comes to rest clear of the letters. The slam-in is kept, as asked.

## Full re-check (all OK)
- **Facts (cached pages opened again):**
  - scrape_4d07a1ddd352: "7Shots on Goal1", "20Shots13" and "3Big Chances Created2".
  - scrape_2b09c4f0fd13: xG 1.82 / 1.72, and 7 (35%) v 1 (8%) shots on goal.
  - scrape_9b7fc45b6435: Safonov GA 1 / SV 6 / SOGA 7, Suzuki GA 1 / SV 0 / SOGA 1, and PSG "4-2-0, 14 PTS".
  - scrape_399d484695a6 (psg.fr): Luis Enrique, verbatim: "It's a brilliant point".
  - scrape_fc1f4d6d2e3c (psg.fr): "maintaining their unbeaten record in the competition this season".
  - The Ferran Torres and Pacho numbers were checked in round 1. reel.json and the caption have not changed since then (the only change in commit 46aab50 is templates/match-reel.html).
- **Hook:**
  - 9 words. The payoff is spoken by about 2.8 s (voice.wav silencedetect: the second phrase ends at 2.79 s). The audio is unchanged.
  - Frame 0 shows the full payoff (VILLA 7 / PSG 1 / ON TARGET) and the stamp.
- **Watch:**
  - No clipped or overlapping text at rest, and no empty cards. The captions match each card. Emotions fit each beat: smug hook, angry Torres, laughing Suzuki.
  - The card fade-outs between beats are normal transitions.
- **Tone and banter:** 2-3 jabs (Torres, Suzuki, the robbery CTA). Each is about football and backed by a number. No red lines crossed and no swearing. Banter is false (a draw), which is correct.
- **Trends:**
  - trends.json exists, and the Reddit attempt is logged (RSS 404).
  - "Unbeaten" is talking point t2 (strong), and the Enrique quote is t1 (strong).
  - No rejected claims are used, and there are no fan-buzz claims.
- **Specs:**
  - Video: 1080x1920, H.264 + AAC, 30 fps.
  - Length: 35.3 s (the maximum is 40 s).
  - Beats: 6.
  - Spoken words: 73.
  - Loudness: -14.7 LUFS.
- **Motion v2 and share CTA:** the hook is a kinetic card and fits the frame. The share line is in the outro and is the caption's last line before the hashtags.
- **Caption:**
  - The first line is the hook plus the debate question.
  - 9 hashtags.
  - Every number in it is sourced (checked in round 1, unchanged).
