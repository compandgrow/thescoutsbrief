FIX

# Review: real-betis-atletico-madrid-2026-12-06 (round 2, the last round: escalate to the user)

Reviewer, 2026-12-07. This review covers the render of `out/reel.mp4` from 00:25:37 UTC, made after commit 69dbaa6 (line-height 1.1, t3 banter line).

What I looked at:
- the contact sheets `out/review_a.jpg` (2 fps) and `out/review_b.jpg` (1/4 fps), both regenerated;
- frame 0 at full size, plus 4x close-ups of the É / "BETIS" join;
- beat 0 at 2 fps and the hook words at 2.3-3.3 s at 5 fps;
- the beat 3 card at 17.5 s, full size.

## Fix list

1. **Beat 0 (hook / cover), visual: a regression from the line-height change.**
   - **Problem.** Raising `.kin` to line-height 1.1 pushed the four hook lines down about 47 px. The "BRICK WALL?" stamp now sits behind the presenter's head (`#presenter` top 790 px, z-index 3). On frame 0, which is the cover, the stamp reads "BRICK WAL" and the rest is hidden behind the gorilla. The same happens when the stamp lands at about 4.5 s. Round 1 had the whole stamp visible.
   - **Fix.** In `templates/match-reel.html`, change the `.kstamp` `margin` from `22px 0 0 8px` to `-26px 0 0 8px`. That takes back the 47 px, so the stamp sits where it did in round 1. Keep line-height 1.1. Then re-render and check that frame 0 shows the whole "BRICK WALL?" stamp clear of the head.
   - **Alternative.** Give `.kstamp` a z-index above the presenter, for example `z-index:4` (it is already `position:relative`).
   - **Scope.** Change only the template. No script, voice or data changes are needed.

Round-1 fixes now resolved:
- **Fix 1 (accent).** The É in "ATLÉTICO" now has a clear gap, about 8 px at 1080 wide, below "BETIS" on frame 0 and through the beat. "BETIS" no longer reads as "BETİS".
- **Fix 2 (banter line).** Option (b) was taken, and the new line is verified below.

Because this is the second FIX round, I am escalating to the user rather than looping. The only open item is the one-line CSS change in fix 1 above. Everything else passes.

## Beat 3 line verified (t3, strong)

The line is "Ha! Two-nil up. Five-four up. Still lost. Eleven points behind Barça." The card sub is "Atlético: 3rd, 11 pts behind Barcelona".

- **ESPN LaLiga table** (`data/research/scrape_659039196db4.json`), rows in order:
  - 1 BAR: 16 games, 45 pts
  - 2 RMA: 16 games, 37 pts
  - 3 ATM: 16 games, 11-1-4, GA 20, 34 pts
  - 4 BET: 15 games, 30 pts
- **BBC Sport table** (`data/research/scrape_f6f0b99b5b1c.json`): Barcelona 16 games, 45 pts. The same page lists "Atlético Madrid, Position 3, Points 34" and Atlético 16 games, 11-1-4, GA 20, 34 pts.
- **ESPN match page** (`data/research/scrape_95dfa402ace7.json`): the table shows Barcelona 45 and Atlético 34. The header reads "11-1-4, 34 PTS".

Result: 3rd, and 45 − 34 = 11. This is `talking_points` t3 with strength strong, and it is listed in reel.json `trends_used`.

- **Sources.** The card's source line ("ESPN/PA recap · ESPN LaLiga table") is correct.
- **Stamp.** The "BOTTLED IT" stamp sits clear of the text and the presenter.
- **Captions.** The spoken subtitles ("…STILL LOST. ELEVEN… POINTS BEHIND BARÇA") match the card topic.
- **Length.** Beat 3 runs 5.2 s (14.76-19.97 s), under the 8 s maximum.

## Re-checked (all OK)

- **Facts.** Everything except the stamp position is the same as round 1, and the round-1 source checks still stand:
  - 14 in 15 (BBC report, ESPN table A 20 − 6);
  - 0.27 xG from 3 goals (ESPN shot map). The card counts up through 0.21 and 0.25 and settles on 0.27;
  - Oblak: GA 6, SV 3, SOGA 9, xGOTC 3.32, GP −2.68, the worst in the match;
  - one-on-ones 0 / 3 and shots on target 7 / 9 (BBC Opta).
  - No club-leaning papers are used and no grades appear.
- **Hook.**
  - Timing (`timing.json`): beat 0 runs 0.05-5.21 s.
  - Payoff: "Betis six" is on screen and spoken by about 0.5 s, and "14 / FOURTEEN" lands at about 2.3 s, inside the 3 s limit.
  - Length: the hook is 10 words, which is the maximum.
  - Cover: frame 0 shows the whole payoff text (6 / 14 / 15 league games) with no clipped line.
  - Kinetic words land as they are spoken.
  - The stamp issue is fix 1.
- **Tone, wind-up and banter.**
  - **Jabs.** There are 3, each backed by a number: "BRICK WALL?" (14 in 15), "BOTTLED IT" (2-0 and 5-4 up, lost, then 11 behind), and "the fan who bragged about that defence".
  - **Red lines.** There is no swearing, no personal remarks and nothing over a red line. Banter here is about results and tables, which `config/teams.json` allows.
  - **Banter rules.** `result_context.banter` is true and `favourite_lost` is false. Beat 3 uses the `laughing` presenter.
- **Trends.**
  - trends.json exists, and the Reddit attempts are logged (all 404).
  - The reel uses t1 (medium) and t3 (strong).
  - There are no form-run claims and no fan-opinion claims.
  - The old "8 pts dropped" storyline has been removed.
- **Specs.**
  - Video: 1080x1920, H.264 + AAC, 30 fps, 32.7 s (the maximum is 40, the target 28-35).
  - Beats: 6 (allowed 5-8), and the longest is 5.9 s (the maximum is 8).
  - Words: 67 spoken (the maximum is 110).
  - Loudness: integrated −14.8 LUFS (LRA 2.2), within about 1 dB of −14, so it passes.
- **Cards.**
  - There are no empty cards, and the subtitles stay in sync.
  - The compare, player and outro cards read clearly at phone size.
  - Only the hook stamp is a problem (fix 1).
- **Caption** (`caption.txt`):
  - The first line is the hook. The debate question is present.
  - The table line ("3rd, 11 points behind Barcelona; Betis are 4 behind them with a game in hand") matches t3 and the new beat 3 line.
  - The share CTA is the last line before the hashtags and matches the outro.
  - There are 9 hashtags (within 6-10) and no unsupported claims.

---
## After round 2 (orchestrator, 2026-12-07 00:30 UTC)
Round-2 item fixed: `.kstamp` margin set to -26px in templates/match-reel.html (restores the pre-1.1 stamp position) and the hook card given `size: 100`; re-rendered (32.7 s). Checked frame 0 (cover) and 4.8 s: "BRICK WALL?" fully visible above the presenter, É clear of the line above, all four hook lines fit. Beat 1 card counts up to 0.27 (frames before ~5.8 s show the count-up in progress).
Two FIX rounds used, so per reviewer.md this is ESCALATED to the user and NOT posted. No third review was run.
