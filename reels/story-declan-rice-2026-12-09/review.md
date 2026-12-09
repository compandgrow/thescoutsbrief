PASS

# Review: story-declan-rice-2026-12-09 (Scout Files #13, Declan Rice), round 2

Reviewed 2026-12-09 against the re-voiced and re-rendered out/reel.mp4 (40.63 s), the updated reel.json, caption.txt and timing.json. I remade out/review_a.jpg and out/review_b.jpg from this file and checked frames 0, 140 and 150 (the hook stamp) at full size.

All three round-1 fixes are done. Nothing new is blocking.

1. **Fix 1 (hook) done.** Beat 0 now says "Released by Chelsea at fourteen. Now Arsenal's until twenty thirty-one." That is 10 words.
   - Silencedetect on voice.wav: "Released" 0.05-0.46 s, "by Chelsea" 0.55-1.25 s, "at fourteen." 1.40-2.27 s. The payoff ends at 2.27 s, inside 3 s.
   - Kinetic `word_at` was re-timed to the new audio: 14 lands at about 1.55 s and 2031 at about 4.05 s.
   - The CASE OPEN stamp (`stamp_at` 4.4) is held for about 0.7 s before the cut.
   - Frame 0 (the cover) shows the full card "RELEASED AT 14. NOW ARSENAL'S TILL 2031." with the stamp, and no line is clipped.
   - The name is on screen from frame 0 in the kicker and pill.
2. **Fix 2 ("club-record") done.**
   - Beat 1 now reads "Then Arsenal paid West Ham a hundred and five million." (caption: "£105 million").
   - caption.txt now reads "Arsenal paid £105m for him."
   - The £105m fee from West Ham is confirmed by BBC (scrape_d50cac951431), Sky (scrape_9fbc4ac597c1) and the Guardian (scrape_fe108cc8f65c, 15 Jul 2023).
   - "club record" is no longer used anywhere.
3. **Fix 3 (length) done.** "And the wild part?" is cut. The reel is now 40.63 s: the voice ends at 39.38 s and the file has a 1.2 s tail. That is inside the 45 s cap and at the top of the 30-40 s target.
   - Board item 5 (3-0 v MADRID) was re-timed and pins on "Real Madrid" at about 24.0 s.
   - The x2 stamp lands on "Then another" at about 28.3 s.
4. **Board / 7d re-checked on the new render.**
   - The £105M note pins as "hundred and five million" is said, at about 7.0 s.
   - 22 + 37 and CHAMPIONS pin during beat 2.
   - The Rice quote pins during beat 3.
   - No items overlap. The x2 stamp sits only on its own clip, and the hat stays clear of the CHAMPIONS clip.
   - Every item is visible before the outro.
   - The share line "Send this to a Chelsea fan" is in the outro script, and it is the caption's last line before the hashtags.
5. **Facts unchanged from round 1 and still confirmed** in the cached pages (see the round-1 notes below): 14, 2031, £105m from West Ham, 22 goals + 37 assists in 177 games, the 2025-26 title, the verbatim "really deflating" and "a bit more to him", and the two free-kicks v Real Madrid on 8 Apr 2025 as his first ever. Nothing comes from `rejected` or `never`. The host is frog2d and is visible throughout.
6. **Specs:** 1080x1920, H.264 + AAC, 30 fps, 40.63 s, 6 beats, -14.7 LUFS.

---

# Round 1 notes (kept for the record; verdict was FIX)

# Review: story-declan-rice-2026-12-09 (Scout Files #13, Declan Rice), round 1

Reviewed 2026-12-09 against reel.json, caption.txt, timing.json, out/reel.mp4 (44.00 s), data/stories/declan-rice-2026-12-09/story.json, config/stories.json, config/format.json and the cached source pages in data/research/. I remade out/review_a.jpg and out/review_b.jpg, and also checked the first 3 frames and full-size stills at 0, 15, 22.5, 29.5, 33 and 41 s.

The layout, quotes and specs pass. Three script issues block posting.

## Required fixes

1. **Beat 0 (hook): the payoff lands after 3 s, and the line is over 10 words.** Silencedetect on voice.wav gives these times: "Declan Rice." 0.05-0.99, "Released" 1.20-1.54, "by Chelsea" 1.62-2.39, "at" 2.48-2.85 and "fourteen." 2.97-3.37 s. So "fourteen" ends at 3.37 s, which misses `payoff_within_s` 3. The spoken cold open is also 12 words, and the cold_open note sets a maximum of 10. In addition, the kinetic card shows no text from 0.03 to about 1.2 s while the name is spoken (frames 1-35).
   - Change `say` to `Released by Chelsea at fourteen. Now Arsenal's until twenty thirty-one.` That is 10 words, and the payoff comes by about 2.2 s.
   - Change `caption` to `Released by Chelsea at 14. Now Arsenal's until 2031.`
   - The name stays on screen from frame 0, in the kicker and pill (`SCOUT FILES #13 · DECLAN RICE`).
   - After the re-voice, re-time `word_at`/`stamp_at` from the new audio.
2. **Beat 1 and caption.txt: "club-record" has only one trusted outlet.** Only Sky Sports says it: scrape_9fbc4ac597c1 ("signing for a club-record £105m deal from West Ham in 2023") and Sky's own analysis, scrape_4a9fc1100a1c. BBC (scrape_d50cac951431) and the Guardian (scrape_700d6ea310ee, and the 15 Jul 2023 report, newly cached as scrape_fe108cc8f65c) confirm the £105m fee from West Ham but not "club record". The Guardian calls it "the most expensive British player", which is a different claim. That falls short of the evidence rule of 2 trusted outlets or 1 official source.
   - Change `say` to `Then Arsenal paid West Ham a hundred and five million.`
   - Change `caption` to `Then Arsenal paid West Ham £105 million.`
   - In caption.txt, change `Arsenal paid a club-record £105m for him.` to `Arsenal paid £105m for him.`
   - The board note already reads "£105M · FROM WEST HAM", so it needs no change.
3. **Length: 44.0 s is over the 30-40 s target in config/stories.json (it is under the 45 s cap).** Beat 4 is 9.2 s. Cut the filler `And the wild part?` from beat 4 (say + caption), so the beat starts `Real Madrid, April twenty twenty-five.` Re-time board item 5 (3-0 v MADRID) and the x2 stamp to the new audio. With fixes 1 and 2, the reel should come to about 41 s.

## Checked and passing

4. **Facts (7b): cached pages opened and confirmed.**
   - **BBC Sport, 8 Dec 2026 (scrape_d50cac951431):** "until 2031", "£105m in the summer of 2023" from West Ham, and "22 goals and provided 37 assists in 177 games in all competitions".
   - **Sky Sports (scrape_9fbc4ac597c1):** "177 appearances … 22 goals and 37 assists" and "Premier League champions until 2031".
   - **Released at 14:**
     - Premier League (official, scrape_c2f02745aa3c): "released by Chelsea when aged 14".
     - Sky (scrape_3d333a7cf277): "I was released by Chelsea at 14 years old".
   - **Quote on the board and in the voice:** "When Chelsea let me go it was really deflating." is verbatim in Sky (scrape_3d333a7cf277), credited as Soccer AM, 2018.
   - **"a bit more to him":** verbatim in the Guardian, 25 Dec 2025 (scrape_eb80d2405e40): "I think he's got a bit more to him". The Guardian names Dave Hunt as Carr's scout.
   - **3-0 v Real Madrid, two free-kicks, first of his career:**
     - BBC (scrape_0196b4f21f1c), published 8 April 2025, title "Arsenal 3-0 Real Madrid … scoring two free-kicks", with Rice's quote "To score my first free-kick in a game".
     - Guardian (scrape_700d6ea310ee), Cresswell: "That was the first time he'd scored a free-kick in his career".
   - **"This week? Madrid again.":** Guardian 8 Dec 2026 (scrape_5876be8c34c0) says he is "set to face Real Madrid … on Wednesday night". No result is claimed.
   - **League title:**
     - BBC: "ending their 22-year wait for the Premier League title last season".
     - Sky: "won the Premier League title".
     - The producer removed the board's "First title in 22 years" line, which had only BBC as a source.
   - Nothing in the reel comes from `rejected`: no wages, no Player of the Year, no family details, no workload or dead leg.
   - Nothing falls under `never`.
5. **Host:** `presenter: frog2d`. Inspector Croak is visible in every frame. The emotions fit each beat: shocked on the hook, smug on the fee, disappointed on the release quote, excited on the twist.
6. **Watch it / 7d:**
   - Frame 0 (the cover) shows the full kinetic hook "RELEASED AT 14. NOW ARSENAL'S TILL 2031." with the CASE OPEN stamp, and no line is clipped.
   - The board items don't overlap. The x2 stamp sits only on the 3-0 v MADRID clip.
   - Every item is visible before the outro card, and the hat clears the middle column (CHAMPIONS clip).
   - The captions match the card topics.
   - Outro: the open question "bargain or overpay?" plus the share line "Send this to a Chelsea fan" plus "follow for the next Scout File". The share line is also the caption's last line before the hashtags.
7. **Specs:** 1080x1920, H.264 + AAC, 30 fps, 44.00 s (cap 45), 6 beats, -14.7 LUFS integrated.
8. **Tone and caption:** no jabs at anyone's life. Apart from fix 2, the caption makes no unsupported claims.
