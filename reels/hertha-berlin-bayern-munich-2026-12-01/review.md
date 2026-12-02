PASS

Review round 1 of hertha-berlin-bayern-munich-2026-12-01 (format v6). Reviewer, 2026-12-02.

## Changes before the render (producer → scriptwriter)
The first voice pass of the original script ran **40.13 s**, over the 40 s maximum. In that pass the hook's payoff ("…Bayern scored six") landed at about 4.6 s, after the 3 s limit, and beat 3 ran 8.6 s, over the 8 s per-beat limit. Before any render, the script was revised:
- **Beat 0:** now "Bayern six. Hertha had conceded nine in thirteen league games." The card is reordered so it reads BAYERN: 6 first.
- **Beat 1:** "twenty on target faced" is no longer spoken. It is still on the card.
- **Beat 3:** "from defensive midfield" is cut.
- **Beat 4:** "Runners-up three times" is cut from `say`. It is still on the card's sub line.

The stills also showed two layout faults, both fixed in reel.json:
- **Banter card:** the HIT FOR SIX stamp covered the sub line. The sub is now the shorter "Runners-up 3 times. Never won it."
- **Player card:** the presenter's head covered the bottom row of stats. The card now has 3 stats in one row (goals 3, shots on target 5/5, career hat-trick 1st). The passes figure was dropped from the card.

The caption's first line now matches the new hook and keeps the question: "Bayern 6. Hertha let in 9 in 13. Pavlović or Olise?"

## Facts (raw cached pages opened)
- **Hook, 9 conceded in 13 league games (12 W, 1 D):** fcbayern.com live ticker (scrape_85fcc57850bc.json) says "won 12 and drawn one of their 13 league matches this season, conceding just nine goals". trends.json t1 is strong.
- **"2. Bundesliga leaders" and first defeat:** the same page says "first defeat of the season on Bundesliga 2 leaders Hertha".
- **Score 6-1:** the ESPN header in every ESPN scrape.
- **Beat 1, Gersbeck 14 saves, 20 on target faced, 6 conceded:**
  - ESPN player stats (scrape_2e02c448a482.json): "GA 6 | SV 14 | SOGA 20".
  - ESPN Match Leaders (scrape_ec1529c5bea4.json): "14 M. Gersbeck 20 SOGA, 6 GA".
  - BBC (scrape_2f92c4564203.json): "Goalkeeper saves 4 / 14".
- **Beat 2, Pavlović G3 A0 SOG5 SHOT5 and Olise G1 A1 SOG5 SHOT6:** both rows checked in the ESPN player-stats table (scrape_2e02c448a482.json).
  - Olise's assist is confirmed by BBC live text: "Goal! Bayern Munich 5 … Pavlovic … Assisted by Michael Olise following a fast break". This also backs "set up the fifth" in the caption.
  - "On his return" comes from the ESPN/PA report (scrape_be87bdf7f0fe.json): "Olise needed just two minutes on his return from injury".
- **Beat 3, first career hat-trick and 5 of 5 on target:**
  - fcbayern.com: "Pavlović netting the first hat-trick of his career".
  - ESPN player stats: SOG 5, SHOT 5.
  - The caption's 66/69 passes is in the same ESPN row.
- **Beat 4, final in Hertha's stadium, runners-up 3 times, never won it:** fcbayern.com says "Hertha, whose stadium hosts the final, have never won the DFB Cup, although they've been runners-up three times."
- **Caption, 20 of 33 shots on target:** BBC Match Stats "Shots 33 / 12", "Shots on target 20 / 5".
- **Disputed facts in trends.json notes:** none of them is used anywhere (say, cards or caption).
  - The 67' scorer is not named.
  - Kimmich's 12' goal is not mentioned.
  - No substitution minute appears.
  - The Codjo-Evora yellow minute does not appear.
- **Nothing from `rejected` is used:** not the BBC "more goals than all season" caption, not the H2H stats, not the injuries, not Kimmich's ban.
- **Names and sources:** names are spelled as in the data (Pavlović, Olise, Gersbeck). No club-leaning paper is used and no grades are given.

## Watching the reel (review_a, review_b, review_f0)
- **Frame 0** is the full hook card (BAYERN: 6 / HERTHA: 9 CONCEDED IN 13 LEAGUE GAMES) and works as the cover.
- **Text:** no text is clipped or overlapping. After the fixes, the stamp sits clear of the sub line and the player stats sit above the presenter.
- **Cards:** no card is empty except during the normal 0.3 s card transitions.
- **Subtitles** stay in sync with each card's topic.
- **Emotions:**
  - Beat 0: smug.
  - Beat 1: shocked, with a sweat drop, then smug.
  - Beat 2: excited, then neutral.
  - Beat 3: excited, then happy.
  - Beat 4: laughing, then smug.
  - Beat 5: happy.

## Hook
- The payoff "Bayern six." ends at **0.98 s** (silence detection on voice.wav). The limit is 3 s.
- The hook is 10 words (limit 10).
- The payoff is on frame 0.
- t1 (`use_for: hook`) is in the hook with both clubs named.

## Tone, wind-ups, banter
- **Jabs:** there are 2, each backed by a number.
  - Fake sympathy for the keeper: 14 saves, still 6.
  - "Ha! The final's in Hertha's own stadium. Never won it.": runners-up 3 times, 0 wins.
- **Red lines:** no swearing, injuries, personal remarks or tragedy references.
- **Banter beat:** `result_context.banter` is false (Hertha is not a watched rival). The banter card is allowed as tone, because Hertha are the opponents of a favourite.

## Trends
- trends.json exists and records the Reddit attempt (RSS 404, thread null).
- Only t1 and t2 are used, and both are strong.
- No fan-opinion line is used, which is correct because fan_buzz is empty.
- There are no form claims.

## Specs
- **Video:** 1080x1920, H.264 + AAC.
- **Duration:** 34.37 s (target 28-35 s, max 40 s).
- **Beats:** 6 (allowed 5-8). The longest is 7.44 s (limit 8 s).
- **Spoken words:** 70 (limit 110).
- **Loudness:** -14.6 LUFS integrated.
- **Two-name question:** "Pavlović or Olise: who broke them?" (6 words) is the first line of beat 2, at 9.77 s. Each name gets one number straight after it.
- **Outro:** repeats the question in 6 words.

## Caption
- caption.txt exists.
- Every claim in it is sourced (checked above).
- The first line is the hook (8 words) plus the question.
- It has 10 hashtags (allowed 6-10).

## Non-blocking notes
- **Hook kicker:** "BAYERN 6–1 HERTHA · 2. BUNDESLIGA LEADERS" could be misread as Bayern being the leaders. It is accurate in context.
- **reel.json `experiment`:** this field still says "about 30 s". The reel runs 34.4 s.
- **Voice:** IndexTTS 2.5 with the scout reference voice. The Echo fallback was not used.
