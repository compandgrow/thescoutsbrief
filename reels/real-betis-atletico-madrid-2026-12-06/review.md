FIX

# Review: real-betis-atletico-madrid-2026-12-06 (round 1)

Reviewer, 2026-12-07. Contact sheets read: `out/review_a.jpg` (2 fps), `out/review_b.jpg` (1/4 fps), plus close-ups of frame 0, the hook build (frames 48-150), the banter card (17 s) and the Oblak card (25 s).

## Fix list

1. **Beat 0 (hook / cover), visual.** The acute accent on the É in "ATLÉTICO" runs into the "I" of "BETIS" on the line above, so the cover reads "BETİS". This shows on frame 0 (the cover) and through the whole beat. Increase the line height of the kinetic card for lines with accented capitals (or move the second line down about 12 px at 1080 wide), then re-render. Leave the text as it is.
2. **Beat 3 (banter), "8 pts dropped from winning positions".** The number is correct. BBC Sport "Season so far" shows "Points dropped from a winning position 8 / 4" (Atlético / Betis), counted after tonight's game. The problem is that the reel says neither whose figure it is nor that it covers the season. The card has no team name, and the line follows a single match where only 3 points were on offer, so "8" can read as an error, or as Betis' figure (theirs is 4). Change the card `sub` to `Atlético: 8 pts dropped from winning positions this season` and the spoken line to "Eight points dropped from winning positions this season." The number is also a season-long storyline (check 6b), and it is not a `talking_points` entry in trends.json; it appears only in insights.json `banter_material`. Do one of the following:
   - (a) Have trend-scout add it as a talking point (BBC season stats, `data/research/scrape_f6f0b99b5b1c.json`) with strength medium or higher, then keep the fixed line.
   - (b) Cut the line, and use t3 (strong) instead, e.g. "Still lost." followed by "Eleven behind Barça now." Check that the beat stays at 8 s or less.

## Verified against cached raw pages (all OK)

- **14 conceded in 15 previous league games.** The BBC report (`scrape_f6f0b99b5b1c.json`) says "having only conceded 14 goals in their 15 previous league matches this season". BBC season stats give Goals conceded 20. The ESPN LaLiga table (`scrape_659039196db4.json`) gives Atlético GP 16, A 20, so 20 − 6 = 14 in 15. The match page header shows 5-6.
- **3 of 6 goals = 0.27 xG.** The ESPN match page shot map (`scrape_95dfa402ace7.json`; `shots_espn.json` n=12/14/15) gives Isco 39' 0.13, C. Hernández 51' 0.13 and N. Deossa 55' 0.01, which sum to 0.27.
- **Oblak.** The ESPN player stats row (`scrape_221fe9d99e19.json`) reads GA 6, SV 3, SOGA 9, xGOTC 3.32, GP −2.68. Valles has GP −0.96, so Oblak's is the worst in the match. The name is spelled as in the data.
- **One-on-ones.** BBC Opta has "One-on-one attempts Atlético Madrid 0 Real Betis 3". Shots on target are 7 / 9 (BBC and ESPN), so "Betis: 9 shots on target" is correct.
- **Game state.**
  - ESPN recap (`scrape_731f0fd029f5.json`): "Betis trailed 2-0, led 4-2 and then went 5-4 behind", and "Alejandro Grimaldo - 81' Pen" (retaken after encroachment).
  - The winner was in "the ninth minute of stoppage time", and Ezzalzouli "finished off a counterattack".
  - The shot map has n=28, 90'+9', Fast Break.
- **Caption.**
  - 61% possession and xG 3.21 v 1.85 are on the ESPN Team Stats (BBC has 60.6%).
  - The ESPN table on the match page gives Barcelona 45, Atlético 34 (3rd, 11 behind), and Betis 30 from 15 games (4 behind with a game in hand).
  - "3 saves from 9 shots on target" is in the ESPN row.
  - The fast-break winner at 90'+9' is confirmed above.
  - No unsupported claims. There are 9 hashtags (within 6-10). The share CTA is the last line before the hashtags and matches the outro.
- **Sources.** No club-leaning papers were used, and no grades appear.

## Other checks

- **Hook.** "Betis six" is spoken by about 0.9 s and "fourteen" at about 3.0 s. The hook is 10 words (the maximum is 10). Frame 0 shows the full payoff (6 / 14 / 15) and the "BRICK WALL?" stamp. The kinetic words land with the voice. The "CONCEDED" slam-in overshoots the left edge for a few frames, then settles fully in frame. Nothing is clipped in the resting state. The issue in fix 1 is the only problem here.
- **Proof.** Beat 1 is the surprise stat, 7 words, with xG on the card only. That meets v7.
- **Tone.** The anger at Oblak (beat 4) uses only his numbers: conceded, xGOT and goals prevented. There are no personal remarks.
- **Wind-up.** There are 3 jabs, each backed by a number: "BRICK WALL?" (14 in 15), "BOTTLED IT" (2-0 and 5-4 up, lost), and "fan who bragged about that defence" (14 in 15). There is no swearing and nothing crosses a red line.
- **Banter.** Atlético are a watched non-favourite and lost, so banter is allowed. Beat 3 uses the `laughing` presenter with "Ha!".
- **Trends.** trends.json exists. `fan_buzz.status` records that the Reddit attempts all returned 404 (`/r/soccer/search` twice, `/r/atletico/hot`, `/r/soccer/hot`). The reel makes no fan-opinion claims. t1 (14 in 15, medium) is used. The caption's table line matches t3 (strong). The reel makes no form-run claims, so the form files did not need recounting. The one trend issue is in fix 2.
- **Specs.**
  - Video is 1080x1920, H.264 + AAC, 33.5 s (the maximum is 40).
  - There are 6 beats (allowed range 5-8), and the longest is 6.0 s (the maximum is 8).
  - There are 69 spoken words (the maximum is 110).
  - Loudness is −14.8 LUFS, within about 1 dB of the −14 target, so it passes.
- **Cards.** There are no empty cards. The subtitles stay in sync with the card topics, and the card text is readable at phone size.
