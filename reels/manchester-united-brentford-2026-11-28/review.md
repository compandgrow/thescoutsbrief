PASS (round 2, 2026-11-29): round-1 fix applied: beat 4 card value "FEB 1937" (static, no count-up; BBC "since February 1937"); video re-rendered, voice/timing unchanged; probe at 23 s and 25.5 s shows it on one line, no intermediate years. Round 1 record below.

FIX

Reviewer, round 1: manchester-united-brentford-2026-11-28 (format v5, IndexTTS voice, 33.64 s)

## Fix list

1. **Beat 4 (stat card "BRENTFORD AT OLD TRAFFORD"): the year counts up and shows false years.**
   - The template counts any numeric `value` up from 0, over about 0.2-1.4 s after the cut (`templates/match-reel.html`, the stat branch).
   - For a year, the in-between frames are false statements on screen. The film sheet (2 fps) caught "1261", "1899" and "1935" above "THEIR LAST WIN HERE, UNTIL TODAY". That is three wrong years in three samples, for about 1 s.
   - A count-up is fine for a quantity (for example, xG rising to 0.40 is a partial total). A year is a label. Any paused frame or screenshot would show a wrong fact. The locked facts rule says every number on screen must come from the data. So this does matter.
   - **Change:** in `reel.json` beat 4 `card`, set `"value": "FEB 1937"` and delete `"decimals": 0`. BBC says "a first win at the stadium since February 1937", and a non-numeric value is drawn as-is with no count-up. The voice and timing do not change, so re-render the video only.
   - Then probe one frame at about 23 s and check that "FEB 1937" fits on one line with no clipping. If it wraps, use `"value": "IN 1937"`, which is also non-numeric.

Everything else passes. After the re-render, the reviewer only needs to check the beat-4 frames again.

## Checked and OK

### Facts, checked against the cached raw pages (not just insights.json)
- **Score 0-4.** The scorers are Wilson 19' and 32', Ajer 82' and Schade 90'+1'. Sources: BBC report in `scrape_df6bb767081a.json`, ESPN commentary in `scrape_6c01741694e6.json`, and the goals in `derived.json`. The reel names no scorer, and the kicker and pill say 0-4.
- **Shots 25 v 12.** ESPN team stats (`scrape_a36ba9e8fbcd.json`) has "25Shots12". The BBC Opta match stats (`scrape_df6bb767081a.json`) have "Manchester United 25 Brentford 12".
- **On target 8 v 4, and 4 of 4 / 0 of 8.**
  - ESPN team stats has "8Shots on Goal4". BBC Opta has "Shots on target 8 / 4".
  - BBC: "scoring with all four of their shots on target". ESPN summary (`scrape_4316c884d912.json`): "all four of their shots on target resulted in goals".
  - The caption's woodwork 2/0 and "three cleared off the line" also check out (ESPN "2Hit Woodwork0", BBC "Clearances off the line 0 / 3").
- **xG 2.39 v 2.30.** ESPN playerstats (`scrape_9cf5002056c1.json`) has "2.39 Expected Goals 2.30". BBC Opta has 2.3875 / 2.3022. The beat-2 card shows "2.39" correctly.
- **"Eight conceded in two league games" (Pochettino).**
  - BBC: "second consecutive 4-0 defeat" and "aggregate score of 8-0 in their last two games".
  - ESPN/AP (`scrape_8fafc8016726.json`): "back-to-back 4-0 routs for Pochettino in his two games in charge".
  - Guardian (`scrape_14d8e9f57d00.json`): "first two league matches have been 4-0 shellackings".
  - `data/form/360.json` lists L 0-4 Liverpool (PL, 22 Nov) and L 0-4 Brentford (PL, 28 Nov). The Sporting 2-2 in between was in the UCL, so "league" is the right word.
  - This is trends.json t1 (strong).
- **First win at Old Trafford since 1937 and no away league win in 10.**
  - BBC: "without a win in 10 away league games ... first win at the stadium since February 1937" and "first win at Old Trafford for 89 years".
  - Guardian: "89-year wait" and "first away victory of the season".
  - ESPN commentary 79': "failed to win any of their last 10 Premier League away games".
  - This is trends.json t2 (strong). Note that "1937" is not in `scrape_8fafc8016726.json`, the AP report that insights cites. It is in the ESPN match and playerstats pages and on BBC, so the claim stands.
- **Dalot as worst player.**
  - Goal 3, "lost the header": the Guardian has "Dalot's hapless inability when rising to head ... the ball going to Kristoffer Ajer". ESPN 82' has "Ouattara beats Dalot to the ball at the far post".
  - Goal 4, "switched off": BBC has "Diogo Dalot switched off for Schade's sucker-punch fourth".
  - 90 minutes: the BBC line-up shows no substitution for Dalot.
  - The card is labelled "SCOUT'S PICK". The name is spelled as in the data.
- **Proof beat (beat 1).** It gives the reason for the paradox (finishing), not a re-count of shots or a control measure.

### Tone and banter
- A favourite lost (`result_context`: banter false, favourite_lost true). The reel has no banter beat, no banter card and no laughing presenter. Brentford is not a watched rival (it is not in `config/teams.json` teams).
- The anger on Dalot is aimed only at his football: two goals and the minute played. Nothing personal and no red line is crossed.
- The jabs follow `banter.tone`, with no swearing and each one backed by a number:
  - hook: "twenty-five shots ... Lost four-nil"
  - beat 1: "United: eight, none"
  - beat 4: "no away league win in ten ... since 1937. Happy to help."
- "Happy to help" is a self-aware dig at our own side after a bad night, which `tone.applies_to` allows. It is not mockery of the winner. Wilson's injury is not mentioned.

### Trends and fan angle
- `trends.json` exists. `fan_buzz.status` and `notes` record that Reddit was tried and failed: `engine/reddit.py match` and `club MUN` both returned RSS 404 in keyless mode.
- The reel makes no claim about what fans think. The question "Pochettino or the players" is framed by the outlets (BBC, Guardian, ESPN) and listed as a theme.
- The trend claims used are t1 and t2, both strong. Nothing from `rejected` is used: no Chapman/Ten Hag, 1961, 1963 or 1930-31 records.

### format.json v5 (tunable)
- **Hook.** 8 words (max 10).
  - Measured on voice.wav: "United twenty-five shots" runs 0.05-1.80 s, "Brentford" 2.15-2.57 s, and "twelve" 2.66-3.05 s. Its energy peaks at 2.8 s, and the tail decays below -30 dB by about 3.05 s.
  - So the 25 v 12 payoff is spoken by about 3.0 s. "Lost four-nil" follows at 3.74-4.84 s.
  - This passes the written rule (payoff number first, no build-up), with almost no margin, like the Sporting "keeper" precedent. Frame 0 is the full cover: "MAN UTD 0-4 BRENTFORD / 25 SHOTS TO 12 / LOST 0-4".
- **Beat 1.** 4.98-9.81 s = 4.83 s (max 6), one sentence, one card row. "Four on target" is said in its first half.
- **Beat 2 start.** 9.93 s (must be by 10 s). It carries the two-name question, which is repeated in the outro and in the caption's first line.
- **Durations.** 33.64 s (target 28-35, max 40). 6 beats (5-8). The longest beat is 6.21 s (max 8 per beat). 66 spoken words (max 110).

### Watch (review_a.jpg and review_b.jpg, plus single frames)
- No clipped or overlapping text and no empty cards, apart from the beat-4 count-up above.
- The captions stay in sync with each card. The emotions fit each beat: shocked, disappointed, disappointed to neutral, disappointed to angry, smug to disappointed, happy.
- **Note, not a fix.** The beat-2 compare card draws one bar for 8 (conceded) against 2.39 (xG). These are different measures, so the bar split means nothing. The row label explains it, and the Lorient reel set the same precedent (SOT · saves), so it is accepted. Future two-name cards should use equal-weight or same-measure rows.

### Specs
- 1080x1920, H.264 + AAC, 33.67 s, -14.9 LUFS (about -14, accepted).

### Caption
- `caption.txt` exists. Its first line is the hook plus the debate question. It has 8 hashtags (6-10 allowed).
- Every claim is sourced as above: 25 v 12, 2.39 v 2.30, 4/4 and 0/8, woodwork 2, three off the line, 0-8 aggregate, Dalot on goals 3 and 4, 10 away games without a win, 1937.
