PASS

# Review: arsenal-tottenham-hotspur-2026-12-06 (Tottenham 1-1 Arsenal, PL)

Reviewer, 2026-12-07. Round 1. I checked every number against the cached raw pages in `data/research/`, not only against insights.json.

## 1. Facts (raw pages opened)
| Claim (where it appears) | Raw evidence | OK |
|---|---|---|
| Arsenal 5 straight draws, all comps (beat 0 say and card, caption) | data/form/359.json recounted: D D D D D W (Spurs, Brentford, Man City, Dortmund UCL, Newcastle, then Hull W 7 Nov). The Hull game sits across a gap (07-11 to 21-11) and is confirmed by three pages: ESPN commentary "fifth straight draw across all competitions" (scrape_faf05780be90), ESPN story "drawn five consecutive games across all competitions" (scrape_7872a7f2e7f9), BBC "fifth straight draw" (scrape_6f69040fcd84) | yes |
| Shots 13 to 10 to Spurs (beat 0, caption) | ESPN team stats "13Shots10" (scrape_0997a5bcbbb2); BBC Opta "Tottenham Hotspur 13 Arsenal 10" | yes |
| Box touches 34 v 18 (beat 1, caption) | ESPN "18Touches In Opposition Box34"; BBC "Total touches inside the opposition box 18 / 34" | yes |
| xG 1.81 v 0.95 (beat 1 card, caption) | ESPN match page Team Stats "1.81 Expected Goals 0.95"; BBC 1.8094 / 0.9516 | yes |
| 39% possession (caption) | ESPN "39% Possession 61%"; BBC 38.9 / 61.1 | yes |
| Kudus 1 goal; volley 0.16 xG / 0.58 xGOT at 37' (beat 2, card sub, caption) | ESPN player stats Kudus row: G 1, xG 0.16 (scrape_13e034c705c7); ESPN shot map "M. Kudus 37' 0.16 xG 0.58 xGOT" (scrape_faf05780be90); "acrobatically volleyed" (ESPN commentary) | yes |
| Raya 2 big-chance saves; faced 1.81 xG (beat 2, caption) | ESPN player stats Raya row: BCS 2, xGC 1.81 | yes |
| Havertz 61 min, 0 shots, 26 touches (beat 3, caption) | ESPN player stats Havertz row: TCH 26, SHOT 0; BBC line-ups "substituted for V. Gyökeres at 61 minutes" | yes |
| Woodwork 2 v 0, post and bar in one move, Porro (beat 4, caption) | ESPN "2Hit Woodwork0"; BBC report "Porro struck the post with a low drive, then saw his effort from the rebound brush off the top of the bar"; ESPN/PA "smashed against a post and then watched his left-footed follow-up hit the crossbar" | yes |
| No north London derby win for Spurs since May 2022 (beat 4, caption) | BBC "first derby win since May 2022"; ESPN story "first north London derby win since May 2022" | yes |
| Gabriel header from Rice free-kick, 74' (caption, ESPN) | ESPN/PA "Gabriel's 74th-minute header", "Declan Rice's free-kick was headed home by Gabriel"; shot map 74' Set Piece Goal | yes |
| 4 points clear at the top (caption) | BBC "Draw leaves Gunners four points clear of Man City"; ESPN headline | yes |
| Real Madrid on Wednesday (caption) | ESPN commentary "Real Madrid, who will visit London on Wednesday"; ESPN story; Rice to BBC | yes |
| "TABLE TOPPERS" stamp | ESPN/BBC table: ARS 1st, 31 pts | yes |

- Sources are ESPN and BBC only. No club-leaning papers were used, and no grades or BBC user ratings appear on screen.
- Player names match the data (Kudus, Raya, Kai Havertz, Porro, Gabriel, Rice).
- The rejected or ambiguous items in insights.json/trends.json are kept off screen as required: the 16' shooter, Porro's woodwork minute, Arteta quotes and "one defeat in nine".

## 2. Watch it (review_a.jpg, review_b.jpg, frame 0, 0-3.2 s at 10 fps)
- Frame 0 (the cover) shows the full payoff: "ARSENAL: 5 / DRAWS IN A ROW / SHOTS: SPURS 13-10" with the "TABLE TOPPERS" stamp.
- Every card matches what is said on its beat. No text overlaps and no card stays empty. The caption bar is in sync throughout.
- Emotions fit each beat: smug hook, shocked box-touches, neutral then smug question, disappointed then angry for Havertz, laughing on the woodwork, happy outro.
- Minor, not blocking:
  - The kinetic slam-in overshoots past the left edge for about 1 frame on "ARSENAL:" (0.1 s) and "SHOTS:" (2.5 s). It settles inside the frame at once, and every settled line fits.
  - Frames 1-2 after the cover show only the kicker, as the kinetic build starts.
  - The beat-2 compare card shows headers only for about 0.3 s while its rows build in.

## 3. Hook
- "Five straight draws" is spoken from 0.05 s. The beat has 9 words (limit 10), the whole hook beat ends at 4.6 s, and frame 0 shows the payoff.

## 4 / 5a / 5. Tone and banter
- There are 3 jabs, each backed by a number:
  - "TABLE TOPPERS" over 5 draws and being out-shot 13-10
  - "Ha! Post and bar... still no derby win since May 2022" (woodwork 2 v 0, t2)
  - the share CTA "moral victory" (draw, no derby win)
- No swearing, nothing personal, no red-line content.
- The Havertz anger is aimed at his numbers (anger_worthy true).
- result_context.banter is false (a draw between two watched rivals, and no favourite lost). The laughing beat is a wind-up allowed by banter.tone, which applies to every team, and it is number-backed.

## 6a / 6 / 6b. Trends and fans
- trends.json exists. fan_buzz.status records the Reddit attempt and the exact 404 errors (/r/soccer/search, /r/coys, /r/Gunners).
- No fan-opinion claims are made.
- Every trend claim maps to a talking point marked strong:
  - 5 straight draws, 4 points clear, Real Madrid on Wednesday: t1
  - no derby win since May 2022: t2
- Form recount matches data/form/359.json (5 D). Nothing used comes from `rejected`.

## 7. Specs
- 1080x1920, H.264 + AAC 44.1 kHz stereo.
- 33.0 s long (max 40), 6 beats (allowed 5-8), 63 spoken words (max 110).
- Integrated loudness -14.6 LUFS (target about -14).

## 7d. Motion and share line
- The hook uses a kinetic card, and its settled lines all fit the frame.
- The share CTA is in the outro "say" and is repeated as the caption's last line before the hashtags.

## 8. Caption
- caption.txt exists. Its first line, "5 straight draws. Kudus or Raya?", is 6 words and carries the debate question.
- 9 hashtags (allowed 6-10).
- Every claim checks out against the raw pages (see the table above).
