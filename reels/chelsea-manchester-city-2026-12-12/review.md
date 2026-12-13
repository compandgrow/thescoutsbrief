# Review: chelsea-manchester-city-2026-12-12 (MCI 3-3 CHE, PL)

Verdict: **FIX** (2 items, both small; every number checked out)

## Checks
1. Facts: PASS. Rechecked in the cached pages and raw data.
   - BBC page (scrape_ef5e8f9f88be): shots 15 v 7, on target 6 v 3, saves 0 v 4, touches in box 34 v 9, corners 13 v 5. Rogers 6.59 is the highest reader rating and Player of the match. The 100th appearance and first headed goal are in the 19:54 live post.
   - ESPN page (scrape_353decbecf86): Haaland 6 shots, 3 on target; Martinez 4 saves. Goal timeline Colwill 20', Haaland 52', Ndiaye 62', Rogers 74', Palmer 78', Colwill OG 84'. Led 1-0 and 3-2 holds.
   - shots_espn.json recount: City 4 shots in the first half (30', 30', 42', 45+6') and 11 after. Rogers has 2 shots. Haaland's misses are at 30', 69' and 90+11'. Ndiaye was a half-time sub, goal 62'.
   - Names are spelled as in the data. The rating is credited as "BBC readers". No club-leaning papers were used.
2. Watch it: mostly OK (sheets review_a.jpg and review_b.jpg, plus frames at 0 s, 4.6 s, 28 s). See FIX 1.
   - Compare card, stat cards and outro are readable. Captions follow the card topic. Emotions fit: smug hook, shocked on the saves, laughing on "Ha!".
   - Brief empty frames at cuts are the template-wide ~0.3 s reveal, not a defect.
   - Player card overlap (known template behaviour): the presenter's head covers the lower stat tiles. The "2 shots" tile and "100th" are partly hidden, and the "PL appearance" label reads "arance". The name, 6.59 rating and "74' header" are fully visible. The 100th appearance is not spoken and not essential. Does not hide important info, so not a fail.
3. Hook: PASS. "City: fifteen shots. Chelsea: seven. Fourth draw in six." is 9 words (max 10). "Fifteen" is spoken at about 1 s. Frame 0 shows the whole payoff. See FIX 1 for the stamp.
4. Tone: PASS. No abuse, nothing personal; the jabs are about numbers.
5. Banter and wind-up tone: PASS. `banter` is false and no favourite is involved. The three jabs are all number-backed: the "SO DOMINANT" stamp (15 v 7), "Ha! 3 on target, 3 goals" and the CTA.
6. Trend step and trends: PASS.
   - trends.json exists and notes the Reddit step (404 on all three subs, no fan_buzz).
   - t1 and t2 are strong and in the file. Form 382.json is D L D W D D, which is 4D 1W 1L over six, with no gaps. This matches "4th draw in 6".
   - Rejected items (BBC-only claims, the hotel story, gap to Arsenal) are not used.
   - See FIX 2 on the fan line.
7. Specs: PASS. 1080x1920, H.264 + AAC 44.1 kHz, 38.3 s (max 40; above the 28-35 target, noted only), 6 beats (5-8), -14.6 LUFS, about 77 spoken words (max 110).
8. Caption: PASS. The first line is 7 words and carries the question. All numbers match. The share line is the last line before the hashtags. 10 hashtags.

## FIX list
1. Beat 1 (hook, kinetic card): the "SO DOMINANT" stamp sits across the lower half of the third line, "4TH DRAW IN 6". That line is the paradox payoff. It is on frame 0 (the cover) and during the slam at about 4.6 s. At that point the stamp is oversized and clipped off the left edge ("SO" cut off), and it blocks "DRAW IN 6". Earlier reviews removed stamps that covered text. Fix: move the stamp below the third line, shrink it, or drop it. Re-render and confirm frame 0 shows all three lines unobstructed.
2. Beat 6 (outro) and the caption's last line: "Send this to the City fan who says we did enough." This presents what fans say as fact. trends.json has no fan_buzz (Reddit was unreachable), and "we" is ambiguous in the presenter's voice. Fix: reword so it makes no claim about what fans say. For example: "Send this to the City fan who calls 15 shots dominant." Apply the same change in beat 6's `say` and in the caption.

---

# ROUND 2

Verdict: **PASS**

Fresh frames cut from the new out/reel.mp4 (0 s, 4.6 s, 35 s, and a 4x4 sheet at one frame per 4 s).

## Round 1 fixes
1. Hook stamp: PASS. Frame 0 and the 4.6 s frame both show all three lines, "CITY 15 SHOTS / CHELSEA 7 / 4TH DRAW IN 6", fully legible. There is no stamp, and no text is clipped or covered. reel.json beat 1 has no stamp field.
2. Outro and caption fan claim: PASS. Beat 6 `say` and the caption's last line both read "Send this to the City fan who calls fifteen shots dominant." That makes no claim about what fans think. 15 shots matches the BBC stats already verified in round 1.

## Quick re-checks
- Specs: 1080x1920, H.264 + AAC 44.1 kHz, 38.67 s (max 40; above the 28-35 target, noted only), 6 beats, -14.7 LUFS. Spoken words are about 77 (max 110).
- Hook: 9 words (max 10). Beat 0 starts at 0.05 s in timing.json and "fifteen" comes within the first second or so (inside payoff_within_s = 3). Frame 0 shows the payoff.
- Frames: the cards match their captions, there is no clipped text, and the emotions fit. The player card still has the known template overlap, where the presenter's head covers the lower stat tiles. The name, 6.59 rating and "74' header" stay visible, so this is not a fail.
- Caption: the first line is a question. The numbers are unchanged from round 1. The share line is last before the hashtags.
- Tone, banter, trends: unchanged from round 1 and still PASS. The "SO DOMINANT" stamp jab is gone; the remaining jabs ("Ha! 3 on target, 3 goals" and the CTA) are number-backed.
