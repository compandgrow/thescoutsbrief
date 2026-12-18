# Review: story-mohamed-salah-2026-12-18 (Scout Files #16), round 2

**Verdict: FIX** (round 2 of 2; escalate to the user if not accepted as is. Fix 3 is done, fixes 1 and 2 are only partly done. No factual problems.)

## Round-1 fixes, re-checked on fresh stills of out/reel.mp4
1. Hook stamp (beat 0, still at 3.2 s): PARTLY FIXED. CASE OPEN no longer covers the quote, and all three lines ("THE CLUB HAS / THROWN ME / UNDER THE BUS.'") are fully readable. But the stamp now sits behind the frog's hat, which hides the right half of the "N" in "OPEN". The stamp reads clipped on the cover.
2. Board (beats 1-3, stills at 6.8 s and 12.4 s, with the full-size crop checked): PARTLY FIXED.
   - The Leeds clip no longer touches the "2" note, and "player of the year awards" is complete. Fixed.
   - The "3" note and the "2" note still overlap by about 5-10 px at the edge (the "2" note covers the right edge of the "3" paper, right next to "LEAGUE GAMES").
   - The "Slot's side" clip's top-right corner still overlaps the bottom of the "2" note, just under "AWARDS".
   - The frog's hat also covers the bottom-right corner of the "Slot's side" clip and the bottom edge of the Salah quote clip.
   - All text is readable, but the 7d rule says no overlapping items.
3. Caption first line: FIXED. "Player of the year: 'thrown under the bus.'" is 8 words (max 8).

## Regression checks (all pass)
- Spoken text: all 7 `say` lines in reel.json match round 1 word for word (86 words). Hook is still 9 words (max 10).
- Duration: 35.53 s (max 45 in stories.json, 40 in format.json). timing.json: 7 beats, beat 0 ends at 3.33 s.
- Facts: unchanged and still match story.json: "thrown under the bus" and "we don't have any relationship" verbatim; 3 league games benched; 2 player of the year awards (PFA and FWA); Brighton hint; Inter left out and Liverpool won; March announcement, nine years. Nothing from `rejected` or `never` is used.
- Card text: "3", "2", "Leeds 3-3 Liverpool" and the sources (BBC Sport, Guardian) all agree with story.json.
- Host is frog2d, and the outro has the open question plus the share and follow lines. The caption still ends with the share line, then hashtags.

## Fixes still needed
1. **Beat 0, kinetic card:** move the CASE OPEN stamp left or up (for example a smaller `stamp_dy`, or x about 40 px left) so the frog's hat no longer covers the "N".
2. **Beats 1-3, board:**
   - Move the "2" note right by about 15 px, or narrow both notes, so they do not overlap.
   - Move "Slot's side" down about 20 px, or move the "2" note up, so the two do not overlap.
   - Optionally nudge the Slot clip and the quote clip up so the frog's hat stays off their corners.

Per the reviewer rules, this is the second FIX round, so escalate to the user. The remaining issues are cosmetic (a few pixels of overlap), and the user may accept it as is.
