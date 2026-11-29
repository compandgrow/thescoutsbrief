PASS

Reviewer, 2026-11-29. Reel: lorient-paris-saint-germain-2026-11-28 (PSG 2-0 Lorient, Ligue 1). Format v5 (first v5 reel).

## Specs
- out/reel.mp4: 1080x1920, H.264 + AAC, 37.0 s (max 40; note: above the 28-35 s target), 6 beats (5-8), 77 spoken words (max 110), integrated loudness -14.8 LUFS.
- Voice: IndexTTS 2.5 (Echo reference voice).
- Producer change before render: player card (beat 4) cut from 4 to 3 stats (shots 9, xG 0.71, goals 1). With 4 stats the second row was hidden behind the presenter. "5 on target" is still spoken. No template or presenter code changed.

## Facts (checked against raw files myself)
- Shots 26 v 6, on target 12 v 1: ESPN team stats (scrape_d3af314aa5bf "26Shots6", "12Shots on Goal1") and BBC Opta (scrape_118965a365ba "Shots Paris Saint-Germain 26 Lorient 6"). OK.
- Biggest chance 0.79 xG, Baldé 85' penalty, missed: shots_espn.json shot 28 (Penalty, Off Target, 0.79), the highest xG of all 32 shots. PSG's biggest 0.49 (Akliouche 90'+2', saved), shot 31. OK. Wording: the reel says "biggest chance", meaning the single highest-xG shot, and the card kicker says "BIGGEST CHANCE · LORIENT PENALTY 85'" with the xG value. It never claims more "big chances" (ESPN: big chances created 3 v 0 to PSG), so it agrees with the caveat in insights.json.
- PSG goals 0.10 xG combined (Mayulu 0.04, Dembélé 0.06); the other 24 shots 2.61 xG, 0 goals: recounted from shots_espn.json (26 PSG shots, goal xG 0.10, non-goal xG 2.61, 24 non-goal shots). OK.
- Dembélé 9 shots, 5 on target, 0.71 xG, 1 goal: ESPN Match Leaders in scrape_1e76b6901850 ("9 O. Dembélé F 5 SOG, 0.71 xG"). The shot map also gives 9 shots and 0.71 xG. He scored at 67'. OK. Labelled "Scout's pick" because the web path has no player ratings. OK.
- Mvogo 10 saves: ESPN Match Leaders ("10 Y. Mvogo G 12 SOGA") and BBC Opta saves 1 v 10. OK.
- Six points clear, 29 v Paris FC 23: ESPN table (PSG 12 9 2 1 29; Paris FC 7 2 3) and BBC table (Paris FC 23). ESPN/PA report: "moved six points clear of Paris FC". This is trends.json t1, strength medium. OK.
- Names (Dembélé, Mvogo, Baldé, Mayulu, Ousmane Dembélé) are spelled as in the data.

## Watch (review_a.jpg, review_b.jpg, frame0.jpg)
- Frame 0 (the cover) shows the full hook card "SHOTS PSG 26 LORIENT 6" with the presenter. It is not blank.
- No clipped or overlapping text after the stat fix. Every card has content. Captions match each card's topic. Emotions match their beats: shocked on the hook, smug with a laugh on the missed penalty, smug on the finishing, excited on the pick, happy on the outro.

## Hook and v5 slots
- The payoff number (26 shots to 6) is spoken in about the first 1.5 s and is on the cover. The hook has 10 words (max 10). Note: the paradox half ("Lorient still had the biggest chance") finishes at about 4.8 s. That is acceptable because the surprising number comes first, but the analyst should watch the hook skip rate.
- Beat 1 (proof): 4.4 s (max 6), one sentence, one card row. Its number (0.79) is spoken in the first half of the beat. It gives the reason behind the paradox (the missed penalty) and does not re-count shots.
- The two-name question (beat 2) starts at 9.9 s (needed by 10 s). It is repeated in the outro and in the caption's first line.

## Tone, banter, trends
- banter=false (PSG, a favourite, won). There is no banter beat. There are two light jabs, both backed by numbers: Baldé missed a 0.79 xG penalty, and "even I can't explain that finishing" on 0.10 xG. They are about on-pitch numbers only, with no red lines and no swearing.
- trends.json exists. The Reddit step was attempted (RSS 404 for match and club, recorded in fan_buzz.status). The reel makes no fan-opinion claims. The only trend claim is t1 (medium).
- Caption: every number matches the checks above, and there are no unsupported claims. It has 8 hashtags (6-10). The first line is the debate question (per debate_question_in_caption_first_line).

## Notes (not blocking)
- At 37.0 s the reel is 2 s over the 28-35 s target. If you want a trim, beat 3 ("Even I can't explain that finishing", 6.8 s) is the place.
