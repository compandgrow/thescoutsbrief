# Review: sc-paderborn-07-bayern-munich-2026-12-04 (Bayern 1-0 SC Paderborn 07, Bundesliga)

**PASS**

Reviewed: reel.json, timing.json, out/reel.mp4 (review_a.jpg, review_b.jpg, first frame), insights.json, trends.json, shots_espn.json, derived.json, data/form/132.json and the cached source pages in data/research/.

## 1. Facts (checked against the cached pages, not only insights.json)
| Claim (beat) | Source checked | Result |
|---|---|---|
| xG 2.58 v 2.57, "dead level" (hook card + say) | scrape_e50baa9e5bec.json (ESPN match page Team Stats: "2.58 Expected Goals 2.57", Bayern listed first) | OK. Header figure used; shot-map sums (2.57 v 2.63) are not on screen |
| "Bayern's third-choice keeper" (hook, beat 3) | scrape_03e54b99a3ec.json (ESPN/PA: "third-choice goalkeeper Sven Ulreich"; Kompany: "not just the third-choice goalkeeper") | OK |
| "thirty-eight" (beat 3) | scrape_03e54b99a3ec.json: "The 38-year-old also pushed out..." | OK |
| "man of the match" (beat 3) | ESPN/PA: "Sven Ulreich was named man of the match after making six saves"; fcbayern.com (scrape_b0dff233c8b9.json), Kettemann: "I saw that Sven Ulreich was named Man of the Match" | OK, two sources |
| 6 saves, 6 on target faced (beats 2, 3) | ESPN Match Leaders "Saves 6 S. Ulreich, 6 SOGA"; ESPN Team Stats "Saves 6"; ESPN/PA "six saves". fcbayern.com confirms MOTM and the clean sheet, but gives no save count (6 rests on ESPN + ESPN/PA) | OK |
| "Three of his saves came in the last ten minutes" (beat 3) | ESPN/PA: "three crucial saves in the final 10 minutes"; ESPN commentary saves at Tigges 80', Philippe 82' and 84' | OK |
| xGOT faced 1.33, 0 conceded (beat 3 card) | shots_espn.json: SCP xGOT sum 1.33 across 6 shots with xGOT > 0 | OK |
| "Paderborn after the hour: ten shots. Zero goals." with a card of 10 v 5 shots, 4 v 2 on target, 0 v 0 goals (beat 1) | Recounted from shots_espn.json by minute, 60'+: SCP shots n27, 31, 32, 33, 34, 35, 37, 38, 39, 41 = 10 (first one Tigges 63'; no SCP shot 59-60'); Bayern n28, 29, 30, 36, 40 = 5. On target is taken from xGOT > 0 rather than the unreliable outcome labels: SCP 4 (79', 80', 82', 84', which matches the commentary saves), Bayern 2 (Olise 73', Bischof 74'). xG after the hour 2.07 v 0.29. Only goal Olise 11' | OK |
| Olise 1 goal, 3 shots on target (beat 2 card) | shots_espn.json: Olise 4 shots, xGOT > 0 on 11', 46', 73'; goal 11' (ESPN header) | OK |
| Box touches 32 v 31 (beat 4) | scrape_6f04ef609f75.json (ESPN team stats): "31 Touches In Opposition Box 32" (MUN left, SCP right), so Paderborn 32 and Bayern 31 | OK |
| Table: top, unbeaten 7W 5D 0L, two points clear of Dortmund (outro + caption) | ESPN table in scrape_e50baa9e5bec.json: Bayern 12 7 5 0 +21 26; Dortmund 11 7 3 1 24. ESPN/PA: "two points clear of Borussia Dortmund ahead of the weekend's remaining fixtures". trends.json t2 (strong) | OK. "For now" covers Dortmund's game in hand. The caption's "still unbeaten" sits next to "top of the Bundesliga" and the 7W 5D count, so it reads as league-only, which is correct (Bayern lost to Lille in the UCL, data/form/132.json) |
| Name spelling | "Ulreich", "Olise" as in the data | OK |

## 2. Watch it
- First frame (the cover) shows "XG 2.58 / V 2.57 / WON 1-0" and the DEAD LEVEL stamp.
- Kinetic words land as they are spoken. No clipped text. The compare bars and stat card are readable at phone size.
- Producer fix made before the final render: on the player card, "Sven Ulreich" wrapped onto two lines and pushed the 4th stat tile ("0 goals conceded") behind the presenter's head. The name is now "Ulreich" (one line, the same surname-only pattern as other reels), and all 4 tiles are clear.
- The emotions match the beats: shocked to smug, excited, laughing to smug, happy to smug.

## 3. Hook
- 9 words. "Dead level" (the payoff) is spoken by about 1.5 s, inside the 3 s limit (timing.json beat 0: 0.05-4.59 s).

## 4-5. Tone, wind-ups, banter
- `result_context.banter` is false. The laughing beat is a wind-up jab, not a rival-defeat banter beat.
- There are 3 jabs, each backed by a number:
  - Paderborn: "ten shots. Zero goals"
  - Paderborn: "32 v 31 touches, lovely football, no goals"
  - Dortmund: "two points behind. For now" (table)
- No red lines crossed:
  - no tragedy references
  - none of the injuries (Neuer, Kane, Urbig) mentioned or mocked
  - nothing personal
  - no swearing
- Age 38 is used as praise.

## 6. Trends
- trends.json exists. The Reddit step was attempted and returned 404 through the proxy, as recorded in fan_buzz.status.
- No fan claims are made in the reel.
- t1 and t2 are strong, and every trend claim matches its talking point.

## 7. Specs
| Check | Result |
|---|---|
| Format | 1080x1920, H.264 + AAC |
| Duration | 38.30 s (max 40; above the 28-35 target) |
| Beats | 6 (5-8) |
| Spoken words | 83 (max 110) |
| Loudness | -14.7 LUFS |

Note (not blocking): beat 3 runs 8.25 s, against pacing max_seconds_per_beat 8. If the reel is re-scripted, trim that line first.

## 7d / 8. Motion and caption
- Hook is a kinetic card with every word inside the frame.
- Share line is in the outro and repeated as the caption's last line before the hashtags.
- Caption first line: 7 words, includes the debate question.
- 10 hashtags. No unsupported claims.
