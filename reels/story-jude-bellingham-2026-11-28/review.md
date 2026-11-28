FIX
# Review: story-jude-bellingham-2026-11-28 (Scout Files #9), round 2 (final round): ESCALATE TO USER

The voice fixes worked: the hook payoff now ends at about 2.7 s, and every fact and quote still checks out. One thing blocks the reel: the **on-screen word captions were not updated**. The template renders `b.caption || b.say` (templates/match-reel.html:380). The `caption` fields in reel.json beats 0, 2, 3 and 5 still hold the round-1 text, so the burned-in captions show words the frog no longer says. Two of round 1's fixes are still visible on screen. The fix is mechanical: no re-voice and no new research. This is the second FIX round, so under the reviewer rules it goes to the user instead of another loop.

1. **Beat 2: the caption still reads `THIS VOLLEY. 5-1.`** You can see it in frames at about 9.5-11.5 s. This is round-1 item 2, still on screen. Set `caption` to `1-0 down at half-time, on he came. Then a volley. 5-1.`
2. **Beat 3: the caption still starts `AND THAT'S NOT THE WILD PART.`** You can see it in frames at about 12-13.5 s. This is round-1 item 3, still on screen. The caption is also 4 words longer than the speech, so the word highlight runs behind the voice for the whole beat. Set `caption` to `Mourinho called his 11th place outrageous. 7 World Cup goals. Lovely voting.`
3. **Beat 0: the caption (`"Best midfielder in the world." The voters? 11th.`, 8 words) does not match the speech (`World's best midfielder? Eleventh.`, 4 words).** The `11TH` caption word lights up at about 2.6-2.8 s, after "Eleventh" has already been spoken (2.17-2.67 s). Set `caption` to `World's best midfielder? 11th.` The hook card keeps the verbatim quote.
4. **Beat 5: the caption (`4 goals in his last 5 club games. Tension: created.`) does not match the speech (`Going into this weekend: four goals in five club games. Not bad for eleventh.`).** The words run out of step, and the on-screen punchline is different from the spoken one. Set `caption` to `Going into this weekend: 4 goals in 5 club games. Not bad for 11th.`
5. Then **re-render only** (the voice, timing.json and mix stay as they are). Check one frame per changed beat. If the user OKs it, these fixes can be applied and posted without a round 3, because no fact, voice or timing changes.

Beat 4 (adds quote marks only) and beat 6 (`11th` for "eleventh") are fine as they are.

## Round 1 FIX items
- (1) Hook payoff after 3 s: **resolved.** See the timing below.
- (2) "Then this volley.": **resolved in the voice** ("Then a volley."), **not on screen** (item 1 above).
- (3) Filler "And that's not the wild part.": **resolved in the voice**, **not on screen** (item 2 above).

## What was checked (OK)

**Hook timing (3, 7b):** I ran silencedetect on audio/voice.wav (-35 dB, 0.12 s) and checked 50 ms RMS windows myself. "World's best midfielder?" runs 0.05-1.67 s, pause 1.67-2.17 s, "Eleventh." 2.17-2.67 s (tail decays below -50 dB by 2.75 s). timing.json beat 0 is 0.05-2.836 s. The payoff ends at about 2.7 s, inside 3.0 s. The hook is 4 words (max 10). Frame 0 (the cover) shows the full hook card: "BEST MIDFIELDER IN THE WORLD." VOTERS: 11TH. It is not blank.

**Paraphrase:** "World's best midfielder?" is faithful to Mourinho's "For me, without any doubt, he's the best midfielder in the world." (realmadrid.com, scrape_e138f0b7e65f) and BBC's "without any doubt, the best midfielder in the world" (scrape_2950f2a773c5). It is spoken as a question, not in quote marks. The card keeps the verbatim substring, which appears in both sources.

**Facts in the new and changed lines (I opened the cached pages myself):**
- "Eleventh" / 11th: ESPN rankings (scrape_fc12a09597fb) "11th: Jude Bellingham"; BBC (scrape_3fc7226339e6) "Bellingham finished 11th in the 2026 Ballon d'Or".
- "Then a volley. Five-one.": ESPN 50591878 (scrape_3192f46bcd0e) "60th minute with a brilliant volley with the outside of his boot"; BBC "volley with the outside of his right foot"; official report "sealed the 5-1 final score".
- "One-nil down at half-time, on he came": BBC "trail 1-0 at half-time … On came Bellingham"; ESPN "trailed 1-0 at halftime before Mourinho made a triple substitution"; official "trailing 0-1 at halftime".
- "Going into this weekend: four goals in five club games": BBC "fourth goal in his past five appearances for Real"; ESPN "fourth goal in his past five club appearances". The ESPN player page (scrape_9f03e9adba74) shows Alavés as the Next Match, and ESPN says "next play Alaves at the Bernabeu on Nov. 28". Nothing was played between 24 and 28 Nov, so "going into this weekend" is accurate and stays true after tonight's game. The card is pinned "TO 24 NOV 2026".
- "Not bad for eleventh.": the jab is aimed at the vote and backed by the 4-in-5 number. It is not aimed at a person.
- These are unchanged and re-confirmed: "outrageous he wasn't among the top ten" (official, verbatim; BBC "top 10"); 7 World Cup goals (BBC "scored seven times", ESPN "scored seven goals"); "Today, he has changed how the game was evolving." (BBC, verbatim); "I don't care about the Ballon d'Or, honestly." and "…something for you, journalists, to vote and create a bit of tension." (BBC + ESPN, verbatim); 10 wins in a row and 5 from 5 (official report; ESPN "winning all five UCL matches"); started as a sub (ESPN player page "Sub", BBC "came off the bench").
- Nothing from `rejected` or from stories.json `never` is used. The host is `frog3d`. The outro has the side-taking question plus "Follow for the next Scout File". Tone: every jab is aimed at the vote and backed by a number.

**Watch it:** review_a.jpg, review_b.jpg, frame 0 at full size, and caption frames at 1.0, 2.4, 8.5, 10.2, 12.5, 24.0 and 26.5 s. Cards have no clipped or overlapping text and none are empty. Card topics follow the beats. Beat 1 is a new plain fact of 9 words with the date on the card. The only defects are the stale word captions listed above.

**Specs:** 1080x1920, H.264 + AAC, 30 fps, 35.77 s (format.json max 40; stories target 30-40, max 45). 7 beats (5-8). 77 spoken words (max 110). Integrated loudness -15.0 LUFS (about -14, the same as round 1's -14.9).

**Caption (caption.txt):** it exists. The first line, `"Best midfielder in the world." Voters: 11th.`, is 7 words and verbatim from the quote. It has 9 hashtags and every claim is supported. "Then the volley." is fine: the post text sets up a goal that was widely reported (a 60th-minute volley, in BBC, ESPN and the official report). The definite article in a written description makes no claim that a clip is shown, which was the problem with "this volley" over a text-only card. Optional: change it to "Then a volley." for consistency. Not blocking.
