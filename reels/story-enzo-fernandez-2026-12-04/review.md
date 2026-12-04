FIX

Reviewer, Fri 2026-12-04. Sources were checked against the cached pages in data/research/, not only story.json. Sheets: out/review_a.jpg and out/review_b.jpg, plus close-up frames at 0-5.4 s, 7.6-38.5 s, 22.5 s and 29.5 s.

## What passes
- **Facts in the cached sources.**
  - Booed by Chelsea fans: Guardian 6275d8ce9690 and BBC f522609284a8.
  - £125m, deadline day, five-year deal: BBC 358953dc091e, Sky 59ffd13876c3 and BBC f522609284a8.
  - £107m, Jan 2023: BBC 389df80acb8e, Sky 59ffd13876c3, Guardian 86628872e0e8 and BBC f522609284a8. £106.7m was rejected and is not used.
  - Vice-captain: Sky 109da864b1cf and Guardian 86628872e0e8.
  - Dropped for two games, Port Vale then Man City: Sky 109da864b1cf and Guardian 86628872e0e8.
  - "a line was crossed" is verbatim in both Sky and Guardian.
  - "Would like to live in Madrid": Guardian ("suggested he would like to live in Madrid") and Sky ("Yes, of course").
  - Maresca, his old Chelsea boss, now City manager: BBC 358953dc091e and Guardian 6275d8ce9690.
  - Scored v Arsenal on 29 Nov: Guardian 316c19a98563. Scored v Leeds on 2 Dec: Guardian adfc0ae02a4d and BBC caa73c50cee2 ("Haaland and Enzo Fernandez were the goalscorers in both of those games").
  - Nothing from `rejected` is used. No club-leaning outlets are used.
- **Tone and the `never` list.**
  - "Who won this divorce?" is a club/player-split metaphor, not private life, and it is a two-sided question (cash vs goals).
  - "Foreshadowing" is a light wink at a documented coincidence (the game he missed was against City). It is aimed at football and makes no factual claim. Acceptable.
  - No insults, no fraud or exposed labels, nothing on health or private life.
- **Host and outro.** The host is `frog2d`. The outro has the open verdict question and the share line ("Send this to a Chelsea fan").
- **Specs.** 1080x1920, H.264 + AAC, 39.83 s (max 40), 6 beats, -14.7 LUFS.
- **Cover.** Frame 0 shows the full payoff card ("BOOED BY HIS OWN FANS. THEN £125M." plus CASE OPEN).

## Required fixes
1. **Beat 0 (hook): too long and the payoff is late.**
   - Now: "Enzo Fernández. Booed by his own fans. Then City paid a fortune." This is 12 words; the limit is 10 (format.json `hook.max_words` and stories.json cold_open).
   - Voice.wav silences show the payoff ("City paid a fortune") is spoken at 3.69-5.64 s. £125M slams onto the kinetic card at about 4.3 s. Both are past `payoff_within_s` = 3.
   - The spoken payoff ("a fortune") also differs from the card and the burned-in caption ("CITY PAID £125M").
   - Change: rewrite to 10 words or fewer, with the fee spoken. For example: "Enzo Fernández. Booed by his own fans. Then £125 million." Trim the pauses so "£125 million" starts by 3.0 s, and re-time the kinetic £125M slam to match. Check the result with timing/silencedetect.
   - Optional (learnings: freshness): this week's goals could go on the card's kicker.
2. **Beat 2 voice, beat 2 caption, and the board note "2 / City goals this week": wrong framing.**
   - The goals came on Sun 29 Nov (at Arsenal) and Wed 2 Dec (v Leeds). On a Friday 4 Dec post, "this week" is loose.
   - "City goals this week" also reads as City scoring 2, when City scored 4 across those games (2-2 and 2-0).
   - Change the voice to "City? Two goals in his last two games." Change the beat caption to "City? 2 goals in his last 2 games." Change the board note text to "His goals, last 2 games".
3. **Board, beats 3-4: the frog's hat covers notes.**
   - The hat covers the quote attribution ("— LIAM ROSENIOR, CHELSEA COACH") from about 18 s to 32 s; only "…NIOR" / "…COACH" shows at 18.2 s and 29.5 s.
   - At about 13.4 s the hat also clips the bottom of the £125M note ("BANKED BY CHELSEA").
   - Change: move the second row of items up (for example y 290/300/350 to about 250/260/290) or shrink the board rows so every item's bottom edge stays above the hat line for the whole board, then check frames at 13, 18, 23 and 29 s.
4. **Board, beats 2-4: the left column is clipped by the board pan.**
   - At about 16.8-23.6 s the board drifts left and the "£" of £107M and £125M is cut off at the frame or board edge (visible at 22.5 s).
   - Change: keep a margin of at least 16 px for every item through the pan. For example, start the left column at x ≈ 50, or cap the pan amplitude.
5. **Board: items overlap.**
   - The DROPPED clip covers the end of "VICE-CAPTAIN · SIGNED" on the £107M note at about 7.6 s.
   - The "2" note overlaps the DROPPED clip's right edge.
   - Motion v2 requires no overlapping items. The REUNITED stamp is exempt because it is meant to slam over the board, but keep it off the £125M figure; at 27-29.5 s it covers the "5".
   - Change: respace the top row so the rendered widths with rotation do not touch (for example clip x 470 to 500 and narrower, and the "2" note x 810 to 840). Lower the stamp's y, or rotate it, so it sits across the middle row without covering £125M.
6. **Board quote attribution: present-tense role is wrong.**
   - "Liam Rosenior, Chelsea coach" was true only in April. Guardian (Sep, 6275d8ce9690) calls Chelsea "Xabi Alonso's side".
   - Change to "Liam Rosenior, then Chelsea coach · Apr 2026".
7. **caption.txt: the share line is missing.**
   - format.json `share_cta` requires the share line repeated as the caption's last line before the hashtags.
   - Change: add "Send this to a Chelsea fan." after "Scout Files #12" (as the last line before the hashtags).

Re-render after fixes 1-6, then send back for review. This is FIX round 1.
