PASS

Reviewer, round 2 (2026-11-30): manchester-city-arsenal-2026-11-29 (format v5, IndexTTS voice, 32.10 s)

## Round-1 fixes
1. **Beat 3 now uses one talking point: done.** `say` is now "City: five league games without a win. Still second, six behind Arsenal. Gripping title race."
   - The card label reads "STILL 2ND, 6 POINTS BEHIND ARSENAL" and the `sub` (t2) is gone. Checked on the frame at 16.5 s (review_b3.jpg).
   - The table is in the BBC cache (scrape_9c5f7cbc0b52.json): "Arsenal, Position 1, Points 29 - Manchester City, Position 2, Points 23". It is also in insights.json `table_context`.
   - Talking points used are now t1 (strong) and t3 (medium), and `trend_used` says "t1, t3". "Five" comes from two outlets: BBC "past five league games" and ESPN/AP "five games without a win in the league". data/form/382.json covers only 4 league games (D, D, L, L, with no win), which is consistent with that.
2. **Caption: done.** It now says "City will write to Pro Ref for an explanation" (the statement's own words) and "(City say he was fouled)" (Maresca: "the elbow behind Gigio's neck").

## Re-checks after the rebuild
- Only beat 3 was re-voiced. voice.wav, the mix and reel.mp4 were rebuilt after reel.json.
- **Timing:** the hook runs 0.05-4.26 s, with "four" at about 0.7-1.8 s. Beat 1 runs 4.38-9.53 s (5.1 s). Beat 2, the question, starts at 9.65 s. Beat 3 runs 6.06 s.
- **Sheets** (review_a, review_b, review_b3): frame 0 is the hook card. There is no clipped or overlapping text and no empty card. Captions are in sync with the cards.
- **Specs:** 1080x1920, H.264 + AAC, 32.10 s (target 28-35 s), 6 beats, longest beat 6.06 s, 62 words, -14.6 LUFS.
- All other round-1 checks still hold (see below).

---
Round 1 record:

FIX

Reviewer, round 1: manchester-city-arsenal-2026-11-29 (format v5, IndexTTS voice, 32.40 s)

## Fix list

1. **Beat 3 (stat card "MAN CITY · PREMIER LEAGUE"): three talking points in one reel.** The reel uses t1 (the 90'+6' penalty, beat 2), t3 (five league games without a win, beat 3) and t2 (both sides' third straight draw, beat 3 `say` and card `sub`). The scriptwriter rule allows at most 2 talking points per reel.
   - **Change:** drop t2. `say` → "City: five league games without a win. Still second, six behind Arsenal. Gripping title race." The table comes from insights.json `table_context` (BBC table 29 Nov: Arsenal 29, City 23, 2nd; ESPN/AP the same). Card `label` → "still *2nd*, *6* points behind Arsenal". Delete the `sub`. Set `trend_used` to "t1, t3". Re-voice beat 3 only, then re-mix and re-render.
2. **Caption, VAR line: two wordings go beyond the sources.**
   - "City will write to PGMOL" → the statement says "writing formally to **Pro Ref**" (BBC, scrape_2322385356cd.json). Write "City will write to Pro Ref for an explanation."
   - "(City say Gabriel fouled him)" → City's statement does not name Gabriel. Maresca's words are "the goal that we conceded with the elbow behind Gigio's neck". Write "(City say he was fouled)".

## Checked and OK
- **Facts, checked in the raw pages:**
  - Hook, big chances 4 v 1: ESPN team stats (scrape_7fdc8d8efa7f.json) "4Big Chances Created1". The ESPN match page (scrape_67f22c04d60a.json) agrees.
  - Beat 1, 0.74 xG: shots_espn.json n18 (63', 0.30) and n21 (69', 0.44), both Off Target. Gyökeres came on at 58'.
  - Beat 2: ESPN commentary (scrape_3383c06d45db.json) has the 90'+6' arm incident. ESPN/AP (scrape_1a8227375517.json) has "flapped at an in-swinging corner ... 83rd minute".
  - Beat 3, five league games without a win: BBC ("failed to win any of their past five league games") and ESPN/AP ("five games without a win in the league") = t3, medium.
  - Beat 4, Anderson: ESPN leaders "39 E. Anderson M 43 PASS". BBC users' player of the match 6.48. BBC mark 8 ("dominant performance").
  - Caption: xG 1.92/1.10 (BBC Opta 1.9246/1.1012; ESPN commentary "1.92 to Man City's 1.1"). Shots 15/13. Fernández "early in the second half" and "off Timber, VAR let it stand", per the analyst notes.
- **Hook:** "four" lands at about 0.7-1.8 s (voice silence detection) and the line is 8 words. Frame 0 is the full hook card (ARSENAL 4 / CITY 1 / ROBBED?). The paradox (City feel robbed but made one big chance) is spoken.
- **v5:** beat 1 runs 4.38-9.53 s (5.1 s), opens with its number, one sentence and one value. The two-name question starts at 9.65 s and has a minute for each name (90'+6', 83').
- **Watching** (review_a, review_b, review_f0): no clipped or overlapping text and no empty cards. Captions are in sync and the emotions fit. Count-ups (0.74, 5) are quantities.
- **Tone:** 3 jabs, all on football and backed by numbers: "wasted by sub Gyökeres" (0.74 xG), "Gripping" (5 winless), "Better than his keeper" (Donnarumma BBC users 4.53, mark 4). No swearing and no red line. No banter beat (draw, no favourite: correct). The handball is framed as a question, not as a fact.
- **Trends:** trends.json exists and Reddit was tried (RSS 404s). The reel makes no claim about what fans think. Nothing from `rejected` is used.
- **Specs:** 1080x1920, H.264 + AAC, 32.40 s, 6 beats, longest beat 6.38 s, 61 words, -14.7 LUFS.
