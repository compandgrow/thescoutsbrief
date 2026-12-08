FIX

# Review: story-kylian-mbappe-2026-12-07 (Scout Files #13, Kylian Mbappé), round 1

Reviewed 2026-12-08 by `reviewer` against reel.json, caption.txt, timing.json, out/reel.mp4, data/stories/kylian-mbappe-2026-12-07/story.json, config/stories.json, config/format.json and the cached source pages.

The facts, quotes, hook, outro, share line, caption and specs all pass. One layout problem blocks posting: the host's hat covers the credit line of the Al-Khelaifi quote on the evidence board.

## Required fix

1. **Beat 1 board (on screen in beats 1-3, about 3.6-23.6 s), item 4, the Al-Khelaifi quote (`kind: quote`, x 320, y 265, w 340): unintended overlap with the host.** Frog2d's fedora, plus the steam puffs in the angry beat 2, sits over the bottom of this card for the whole time it is on screen. The second line of the credit, "PRESIDENT · BBC, 2023", is hidden, and the start of the line is cut at "PRESIDENT". I checked this in full-size frames at 15 s and 22.5 s and in a 1 fps crop from 11.5 to 18.5 s. The quote then has no visible outlet or year while it is being spoken. This is not the deliberate stamp-over-note design: the card sits in the middle column, right over the host. Change these in reel.json:
   - Shorten `who` so that it fits on one line, e.g. `"Al-Khelaifi, PSG president · BBC, 2023"`.
   - Move row 2 up to `y: 245` for items 3, 4 and 5 (the 1 YR note, this quote and the £259M note).
   - Move the stamp (item 6) to `x: 650` so that it lands on the £259M note only and no longer covers "free." at the end of the quote.
   - Re-render and check a frame at about 15 s. If the credit line still touches the hat, swap columns the way the Enzo board did: quote at `x: 720, w: 290`, £259M note in the middle.

   The voice, captions and all other cards need no change.

## Checked and passing

2. **Cached sources.** The research cache is gitignored and was missing in this container, so I re-fetched the story's cited pages. The BBC, Guardian and ESPN pages came through the free local fetch. The two realmadrid.com pages needed Firecrawl, at 2 credits; the month total is now 136/800. All files are saved under the same names story.json cites. I opened 13 pages myself:
   - **21 May 2022, age 23:** BBC 61528610 (scrape_7470a3d5b8e6) has the date 21 May 2022 and "The 2018 World Cup winner, 23". The Guardian (scrape_5903a40b9006) has "The 23-year-old" and is dated Sat 21 May 2022.
   - **'scandalous':** BBC says La Liga was "calling the deal "scandalous"". The Guardian has "La Liga vents fury over 'scandalous' decision" and "It is scandalous that a club like PSG".
   - **Tebas quote:** BBC has "...is an INSULT to football." verbatim and calls Tebas "president of Spain's La Liga". The card's "…is an INSULT to football." is a verbatim cut with an ellipsis.
   - **Japan tour, July 2023:** The Guardian 21 Jul 2023 (scrape_6547624cf096) says he was left out "for the pre-season tour of Japan". BBC 66275510 (21 July 2023) says "Japan and South Korea". "Japan" is supported by both.
   - **Extra year turned down, June 2023:** The Guardian, Mon 12 Jun 2023 (scrape_b29589322fa7), says "his decision not to take up the option of a one-year contract extension". BBC 66079624 also says "does not intend to activate the contract extension".
   - **Al-Khelaifi quote:** BBC 66079624 (5 July 2023) has "We cannot let the best player in the world right now leave for free. That is impossible." The card "…leave for free. That is impossible." and the spoken "That is impossible." are verbatim, and the BBC wording is used, as story.json requires.
   - **£259m:** BBC 68309952 has "Al-Hilal, who made a world-record £259m offer for him". The Guardian 15 Feb 2024 has "world record £259m bid … turned down the move".
   - **June 2024 announcement:** realmadrid.com (scrape_997b292a57e8) has "a Real Madrid player for the next five seasons". The date comes from the official URL (03-06-2024), and the reel says only "June 2024".
   - **42 in 44, 2025/26; La Liga 25, Champions League 15:** realmadrid.com, 27 May 2026 (scrape_28944c2cf1c3), has "top scorer in LaLiga with 25 goals", "top scorer in the Champions League with 15 goals" and "42 goals in 44 matches". The stat card shows 42 / 44 / 25 / 15 correctly. Frames before 24 s show the counter counting up from 0.
   - **Benched Sun 6 Dec 2026, Athletic 1-1 Real Madrid:** The Guardian 6 Dec 2026 (scrape_3bc3cc9077ed) has "1-1 draw at Athletic Club earlier on Sunday" and "Mourinho began with Kylian Mbappé on the bench before Wednesday's Champions League visit to Arsenal". In the ESPN line-up (scrape_0d3eda613959), Mbappé is under Substitutions. The reel gives no reason for the bench, following the story.json rejection.
   - **Arsenal v Real Madrid, Wed 9 Dec:** ESPN fixtures (scrape_8e899b1d4f9a) has "Wed, 9 Dec | Arsenal v Real Madrid".
   - **Trusted outlets:** BBC Sport, The Guardian, ESPN and the official club site. No club-leaning papers are used.
   - **`rejected`:** none of its claims appear. There is no contract length, no "on a free" signing, no salary or bonus, no Metz hat-trick, no wages dispute or court case, no reason for the bench and no €300m.
3. **`never` list:** clear. There is nothing on private life, health, court cases, rumours, nationality or appearance, and no "fraud" or "exposed" framing. The jabs ("Again: no.", "Send this to a PSG fan") are about the transfer saga only.
4. **Hook:** "Mbappé said no to Real Madrid. Two years later…" is 9 words (the maximum is 10). Beat 0 runs 0.05-3.26 s, and the frame at 3.1 s shows the subtitle "LATER…", so the open loop lands within 3 s. Frame 0 (the cover) shows the full kinetic card: kicker, "SAID NO TO / REAL MADRID. / 2 YEARS LATER…" and the CASE OPEN stamp. Every line fits the frame with nothing clipped. The stamp overlapping the bottom of line 3 is the stamp design, and the line stays readable. The words slam in as they are spoken.
5. **Beat 1 (setup) rule:** "La Liga called it scandalous. Then PSG dropped him from their tour." These are two plain sentences, each 12 words or fewer. Beat 1 brings a new conflict and does not repeat the hook. The long Tebas quote is on the card only.
6. **Outro:** the open question "Mbappé, PSG or Real Madrid: who won?" is in the say and on the card ("MBAPPÉ, PSG OR REAL MADRID?"), followed by "Follow for the next Scout File."
7. **Share line:** "Send this to a PSG fan." is in the outro say and caption. It is also the caption's last line before the hashtags.
8. **Motion v2:** the hook is a `kinetic` card. The board items pin in as they are spoken, and every item, including the TURNED DOWN stamp at about 21.1 s, is visible before the stat card at 23.96 s. Strings connect the items. Apart from item 1 above, the items don't overlap each other in an unintended way. The stamp over the £259M note is intended. The chapter and outro cards are complete and unclipped.
9. **Host:** `presenter: frog2d` is set, and Inspector Croak is visible in every frame. The emotions fit the beats: shocked on the hook, angry with steam on the "impossible" beat, excited on the twist.
10. **Specs:** 1080x1920, H.264 + AAC (44.1 kHz stereo), 30 fps. Duration is 44.23 s, which is at or under the `duration_s.max` of 45 in config/stories.json. Integrated loudness is -14.7 LUFS (about -14). There are 7 beats (5-8 allowed), and no beat runs over 8 s (the longest is beat 2 at 7.7 s). There are 95 spoken words, within 110. Advisory only: 44.2 s is above the 30-40 s target, but under the cap. I could not hear the audio; the say text was checked instead and is clean.
11. **Subtitles:** in the sheets, the subtitles match each beat's say inside its timing.json window. Numbers are shown as numerals (£259m, 2024, 42, 44).
12. **Caption (caption.txt):** the first line is the hook in 8 words. Every claim is supported by the sources above: "scandalous", the Japan tour, "That is impossible". "A year later" works for the 14 months from May 2022 to July 2023. The question line and "Scout Files #13" are present, the last line before the hashtags is the share line, and there are 9 hashtags (6-10 allowed).

Sheets: out/review_a.jpg (whole film, 2 fps) and out/review_b.jpg (1 frame every 4 s). I also looked at full-size frames at 0, 3.1, 15 and 22.5 s, and at a 1 fps crop of the board from 11.5 to 18.5 s.
