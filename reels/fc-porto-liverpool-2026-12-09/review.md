FIX

# Review: fc-porto-liverpool-2026-12-09 (Liverpool 1-2 FC Porto, UCL)

Reviewer, 2026-12-10. Round 1. I checked every number against the cached raw pages in `data/research/` and against `shots_espn.json`, not only against insights.json.

## Fix list
1. **Beat 1 (proof / two-name question), compare card: the reason behind the paradox is not on screen.** The `sub` line ("Koumas: 0.91 xG, missed the 0.77 xG chance at 0-0 · Alisson: −1.00 goals prevented") is never drawn, because `templates/match-reel.html` → `build()` ignores `sub` for `compare` cards (the frame at 8.5 s shows only the two rows). So the viewer hears and sees just "Koumas 0 of 2 shots on target / Alisson 1 of 3 saves". That is another count of the hook's own measure (shots on target), which `config/format.json` → `structure[1]` and the learnings beat-1 rule forbid (the liverpool-chelsea failure). The real reason, Koumas wasting 0.91 xG including the biggest chance of the match at 0-0, is missing. Exact change in `reel.json` beat 1 `card.rows[0]`: `{"label": "xG · NONE ON TARGET", "a": 0.91, "b": 0, "fa": "0.91 · 0 of 2", "fb": "—"}`. Optionally add a row `{"label": "BIGGEST CHANCE · 37' AT 0-0", "a": 0.77, "b": 0, "fa": "0.77 xG · WIDE", "fb": "—"}`. Keep the `SAVES` row (fb "1 of 3"). The spoken line can stay as it is ("Zero on target" still matches the card). Fixing the template to render `sub` on compare cards would also work. This needs only a video re-render: no new voice, and the beat timing does not change. Then re-check the frame at about 8 s.
2. **Beat 5 (outro): the `sub` is also not rendered.** `build()` ignores `sub` for `outro` too. "Two defeats in a row · Liverpool 7th on 12 pts · top 8 go straight through" (t2) is therefore missing from the screen, although reel.json and the card source claim it. Either render it (same template fix as item 1) or delete the `sub` and its source from reel.json so the record matches the film. t2 is in the caption, so this is not a facts problem.

Everything else passes. After items 1-2, re-render and re-run the frame check. No re-script or re-voice is needed.

## 1. Facts (raw pages opened)
| Claim (where) | Raw evidence | OK |
|---|---|---|
| LIV 7 on target, Porto 3 (hook say and card, caption) | ESPN team stats scrape_5a9bc016f627 "7Shots on Goal3"; BBC Opta scrape_3455c2cbdcfa "Shots on target 7 / 3"; D. Costa SOGA 7 + Alisson SOGA 3 (scrape_827544db727e) | yes |
| Porto's first win in England / 25 visits (hook, caption) | ESPN report scrape_bdbd26ef2f4e "first ever victory on English soil", "after 25 visits to England"; BBC "first-ever triumph on English soil"; Guardian scrape_f4261e04a9e3 "After 25 previous visits to England without a win"; trends t1 strong | yes |
| Koumas 0 of 2 on target, 0.91 xG (beat 1, caption) | ESPN player stats, LIV forwards row 3 = Koumas: TCH 18, xG 0.91, SOG 0, SHOT 2 | yes |
| Koumas 0.77 xG chance at 37', 0-0 (card sub, not rendered) | shots_espn.json n13 "L. Koumas 37' Off Target xG 0.77 Fast Break"; HT 0-0, first goal 60' | yes |
| Alisson 1 save from 3, −1.00 GP (beat 1, caption) | ESPN player stats keeper row: GA 2, SV 1, SOGA 3, xGOTC 1.00, GP −1.00 | yes |
| Porto 0 on target for 79 min, then 3, 2 goals (beat 2, caption) | shots_espn.json: FCP on target only n30 Pepê 80' Goal, n32 Sainz 89' Saved, n33 Sainz 89' Goal; total 3 matches the team stats; ESPN commentary "two goals from just three efforts on target" | yes |
| Diogo Costa 6 saves, 7 faced, +0.81 GP (beat 3, caption) | ESPN player stats FCP keeper row: GA 1, SV 6, SOGA 7, xGOTC 1.81, GP 0.81; BBC saves 1 / 6 | yes |
| LIV after Wirtz's 60' goal: 5 shots, 0 on target, 0.49 xG (beat 4, caption) | shots_espn.json n24-n26, n28, n29 (66', 66', 67', 75', 80'): blocked/off target, xG .12+.04+.20+.10+.03 = 0.49. The shot map has 6 LIV on target against 7 in the team stats. I traced the missing one with the player stats: Ngumoha SOG 1, which is the 31' shot (pre-goal). Every post-60' shooter (Barcola SOG 2 = 15', 53'; Isak 0; Jacquet 0; Gomez 0) has no extra on-target shot, so the claim of 0 after the goal holds | yes |
| Iraola: "I was very happy with the game until the very end." (beat 4 card) | BBC scrape_3455c2cbdcfa, Iraola to TNT Sports: "Honestly I was very happy with the game until the very end." (exact substring) | yes |
| LIV 7th, 12 pts; two defeats in a row; top 8 go through (outro sub, caption) | ESPN table "Liverpool 6 4 0 2 +6 12"; BBC "Liverpool, Position 7, Points 12", "lost two successive games"; data/form/364.json L, L (Porto, Chelsea), recounted; BBC "automatic qualification for the knockout stage" | yes |
| xG 2.13 v 1.44, box touches 43 v 20 (caption) | ESPN match page / BBC Opta 2.1296 / 1.4409; ESPN "43Touches In Opposition Box20" | yes |

- Sources are ESPN, BBC and the Guardian only. No club-leaning papers are used, and no grades appear on screen.
- Names match the data: Diogo Costa, Koumas, Alisson, Wirtz, Iraola.
- Nothing is taken from `rejected`: the 4.4% win probability, the "led at 80' and lost" stat, the L7 D3 head-to-head and the 22-of-25 count are all left out.

## 2. Watch it (review_a.jpg, review_b.jpg, frame 0, full-res frames at 8.5 / 13 / 31.5 s)
- Frame 0 (the cover) shows the full payoff: "LIV 7 ON TARGET / PORTO 3 / 1ST WIN IN ENGLAND" with the "BOTTLED IT" stamp and the "LIVERPOOL 1–2 PORTO · UCL" kicker.
- The kinetic words land as they are spoken. No line is clipped.
- The captions stay in sync with the cards. There is no overlapping text and no empty card, apart from the missing compare and outro `sub` lines (items 1-2).
- Emotions fit each beat: smug hook, shocked at the question, laughing banter, excited for the best player, smug then laughing for Iraola, happy outro.

## 3. Hook
- "Liverpool: seven on target. Porto: three. First win in England." is 10 words (max 10).
- "Seven" is spoken at about 1 s. "Porto: three" ends at 3.18 s (silencedetect on voice.wav) and "First win in England" at 4.94 s.
- The surprising number lands inside 3 s and the cover shows the whole payoff. It is the same measure for both clubs, plus the `best_angle` t1 stakes, with no xG. Pass.

## 4 / 5a / 5. Tone and banter
- result_context.banter is true: a rival lost to a non-favourite, and favourite_lost is false. Beat 2 is a laughing banter beat backed by the shot map.
- The jabs are all number-backed and about football:
  - the "BOTTLED IT" stamp (7 v 3 on target, lost)
  - "Ha! … zero shots on target for seventy-nine minutes"
  - Iraola's "very happy until the very end" (0 on target after the lead)
  - the share line
- That is four counting the share CTA, at the top of the dose. Acceptable, because the Iraola beat is a stat card with his own quote.
- No swearing, nothing personal.
- Red lines: there is no mention of the Diogo Jota tribute, Sainz's shirt, booking or mother, or Van Dijk's absence or injury anywhere in reel.json or caption.txt (grep for jota, mother, shirt, tribute, silva, van dijk, injur: no hits).

## 6a / 6 / 6b. Trends and fans
- trends.json exists. fan_buzz.status records the Reddit attempt and the 404s.
- No fan-opinion claims are made. "the Liverpool fan who says they controlled it" is a wind-up CTA that echoes Tsimikas's and Hargreaves's on-record words, not a claim about what fans say.
- Trend claims:
  - first win in England, 25 visits: t1, strong
  - two defeats in a row, 7th on 12 pts: t2, strong
  - the form recount matches data/form/364.json

## 7. Specs
- 1080x1920, H.264 + AAC 44.1 kHz stereo.
- 35.43 s long: max 40, but just over the 28-35 s target. Note only.
- 6 beats (5-8) and about 69 spoken words (max 110).
- Integrated loudness −14.7 LUFS.

## 7d. Motion v2 and share line
- The hook is a kinetic card and every line fits.
- The share line is in the outro say and is the caption's last line before the hashtags.

## 8. Caption
- caption.txt exists.
- The first line is the debate question (6 words). There are 10 hashtags.
- Every number checked above. No unsupported claims and nothing on the red lines.
