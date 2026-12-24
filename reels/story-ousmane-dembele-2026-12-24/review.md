FIX

Review of story-ousmane-dembele-2026-12-24 (Scout Files #17), round 2, 2026-12-24. One fix is left.

## Required fix

1. **Beat 0 (cover): the "CASE OPEN" stamp now covers the payoff word.** It is clear of the hat, but with `stamp_dy: 0` it sits across the lower part of "TEARS." on frame 0 and at 2.4 s. A larger `stamp_dy` alone would push it back into the hat.
   - In the beat 0 card, set `"size": 96` (the text is now 118) and `"stamp_dy": 55`.
   - By estimate, not rendered, this lifts the text enough for the stamp to sit below "TEARS." and above the hat.
   - Check full-size frames at 0 s and 2.4 s.
   - If it still collides, remove `stamp`. It is optional.

## Round 1 items now fixed

- **Beat 4.** "Then came a new position: through the middle." with the card "role: false nine" is supported.
  - BBC (scrape_43d5265e0d8a) says he was mostly on the right in 2023-24 and "Now he mostly operates as a false nine, inside".
  - ESPN (scrape_367269432945) dates the move from right wing to centre forward to December 2024, after the drop.
  - The `story.json` twist fact is updated to match.
- **Board overlaps.** "BALLON D'OR" is clear of "NEW". "BEATEN" no longer crowds the first quote's date line and covers no text. Both boards are clear of the hat.

## Checks on the new render

- 1080x1920, H.264 + AAC, 34.6 s, -14.9 LUFS, true peak -0.5 dBFS.
- The hook still ends at 2.52 s.
- Frame sheets show no other new problems. Captions match the new beat 4 line.
- Facts, quotes, never list, host, share line and caption passed in round 1. The caption is unchanged.

Audio was not heard. Only loudness and the script were checked.

Note: this is the second FIX round. Under the reviewer rule, if the reel still fails after this fix, take it to the user instead of looping.

## After round 2 (not re-reviewed)
Applied the round-2 fix (beat 0 size 96, stamp_dy 55). Frames 0 and 72 checked by the run: stamp clear of 'TEARS.' and the hat. Not posted; held for the user.
