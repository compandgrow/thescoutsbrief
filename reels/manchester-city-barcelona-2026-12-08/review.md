PASS

Round 2 (2026-12-09). Re-render after the round-1 fixes. Voice: IndexTTS 2.5 (3 lines reused from the cache, 3 generated). 34.00 s, 1080x1920, H.264 + AAC, -14.5 LUFS, 6 beats (5-8), 64 spoken words.

- Fix 1 done. The hook is now "City: two big chances. Maresca said six. Barça: three." (9 words). "City: two" is spoken at 0.05-1.06 s (energy envelope of voice.wav), well inside 3 s. The kinetic card lines land in the order they are spoken (word_at set from the audio: CITY: 2 / BIG CHANCES / MARESCA: "SIX" / BARÇA: 3). Frame 0 (the cover) shows the full card with the NICE TRY stamp, and nothing overlaps (stamp_dy 34).
- Fix 2 done. The beat 3 kicker now reads "BBC FANS' PLAYER OF THE MATCH".
- Re-checked the contact sheets (review_a/review_b). There is no clipped or overlapping text, the captions stay in sync with each card's topic, and the emotions match the beats (smug hook, laughing banter and set-piece jab, excited Raphinha, happy/smug outro).
- The facts, form recount, trends, tone, banter, share CTA and caption from round 1 are unchanged and still hold. Big chances 2 v 3 is in ESPN team stats (scrape_d1b897b89458.json). The quote "six clear chances" is in the BBC article (scrape_94e3eb6e6022.json), and "five or six" is in BBC live (scrape_a0a0778ed19e.json).
- Known data note: _web_sources.json → bbc_match still points to the Celta page (scrape_44f18ce67a1c.json). No number in the reel comes from that page, so it does not block the reel, but it should be corrected in the data records.

---
Previous verdict:

FIX

Round 1 (2026-12-09). Voice: IndexTTS 2.5. Render: 34.83 s, 1080x1920, H.264 + AAC, -14.7 LUFS, 6 beats.

1. Beat 0 (hook): the payoff arrives too late. The line opens with the setup ("Maresca: six clear chances."). The surprising number, "City two", is spoken at about 3.4-3.8 s (energy envelope of voice.wav; the caption at 3.9 s reads "DATA: CITY TWO, BARÇA"), and "Barça three" comes at about 5.0-5.4 s. That misses format.json hook.payoff_within_s = 3. Change: say the payoff first, e.g. "City: two big chances. Maresca said six. Barça: three." (9 words). Reorder the kinetic card so the words land in the order they are spoken (CITY *2* BIG CHANCES / MARESCA: "SIX" / BARÇA *3*), and keep the full card visible on frame 0.
2. Beat 3 (player): the kicker "BBC PLAYER OF THE MATCH" should credit the user vote, because the BBC page gives the "Player of the match" as the users' average rating (8.22). Change it to "BBC FANS' PLAYER OF THE MATCH".

Checked and OK
- Facts (cached pages opened):
  - Maresca quote: BBC article scrape_94e3eb6e6022.json ("create six clear chances"); BBC live scrape_a0a0778ed19e.json ("five or six clear chances").
  - Big chances created 3 v 2: ESPN team stats scrape_d1b897b89458.json and ESPN match page scrape_67d6f3953290.json.
  - Woodwork 0 v 2: ESPN team stats and BBC Opta.
  - Donnarumma's BBC rating of 5: BBC "Man City ratings" ("Made a meal of Barca's opening goal ... 5").
  - Raphinha: BBC user rating 8.22 and Player of the match (scrape_a0a0778ed19e.json); 7 shots and 0.55 xG in ESPN player stats (scrape_cc98ee03fca5.json). His 7 shots are in shots_espn.json, and the 78' goal was his last shot.
  - City shots 8: ESPN and BBC.
  - xG 0.82 (0.8193), open play 0.39 (0.3922) v Barça 1.25 (1.2468), set play 0.43 (0.427): BBC Opta, scrape_a0a0778ed19e.json.
  - Two wins in 11: ESPN report scrape_d0118582070d.json and BBC article.
  - Donnarumma pushed Gordon's cross into the air: ESPN report.
- The correct BBC page is scrape_a0a0778ed19e.json (cm4gn4ex71v4t). _web_sources.json → bbc_match still points to the Celta page, but insights.json cites the correct file.
- Form recount: data/form/382.json is L D W D D D (1W 4D 1L, consistent with "two in 11", which three outlets give). data/form/83.json is W W W W W W, which backs "six straight". Both are trends.json t2/t3, strength strong.
- Trends: trends.json exists. Reddit was attempted (404 on all three calls, logged in notes). No Reddit or fan claims are made; the "Unlucky, or Donnarumma?" question matches the fan_buzz themes.
- Tone and banter: City lost and no favourite played, so the banter beat is allowed (laughing presenter). There are 3 jabs, each backed by a number: "NICE TRY" on 2 v 3 big chances, "Two wins in eleven", and "Lovely set pieces" on 0.39 open-play xG. No swearing, no red lines, no personal jabs; Donnarumma is judged only on his rating and the goal.
- Frames: frame 0 is the full hook card (cover). After the layout fixes there is no clipped or overlapping text: the kinetic stamp moved down with stamp_dy 24, and the banter sub was shortened so the stamp no longer hides it. Captions match the cards and emotions match the beats. The compare card does not show its `sub` line (template), so no unchecked claim appears.
- Specs: 34.83 s (max 40, target 28-35), 6 beats (5-8), -14.7 LUFS.
- Share CTA: present in the outro and as the caption's last line before the hashtags.
- Caption: caption.txt has 10 hashtags; its numbers all match insights.json.
