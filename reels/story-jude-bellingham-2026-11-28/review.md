FIX
# Review: story-jude-bellingham-2026-11-28 (Scout Files #9), round 1

One thing blocks this reel: the hook payoff is spoken after 3 s. Every fact, number and quote checks out verbatim against the cached pages, and specs, tone and the frames are clean. The fix is a script change plus a re-voice and re-render. No new research is needed.

1. **Beat 0 (hook timing): the payoff "Eleventh" is spoken at 3.40-3.91 s, which misses the 3 s rule** (format.json `hook.payoff_within_s` 3; stories.json cold_open "payoff within 3 s"; 7b). Silencedetect on audio/voice.wav (-35 dB, 0.12 s), confirmed by mouth.json, gives: "Best midfielder in the world." 0.05-1.84 s, pause 1.84-2.23 s, "The voters?" 2.23-2.95 s, pause **2.95-3.40 s**, "Eleventh." 3.40-3.91 s. The same issue failed story-alexander-isak-2026-11-26 (3.07-4.0 s).
   - Change `say` to `Best midfielder in the world. Voters: eleventh.` (7 words), or `Best midfielder in the world? Voted eleventh.` Keep the card and `caption` as they are (the caption already reads `Voters: 11th` in spirit; set it to `"Best midfielder in the world." Voters: 11th.` to match the card).
   - Re-voice, then re-check voice.wav: "eleventh" must **end** by 3.0 s. If the TTS still leaves a long dramatic pause before it, cut that gap in the mix rather than adding words.
2. **Beat 2 (wording, minor): `Then this volley.` says "this" when no clip is shown.** The card only has text ("OFF THE BENCH. OUTSIDE OF THE BOOT. VOLLEY."). Change say and caption to `Then a volley. Five-one.` / `Then a volley. 5-1.` Do it in the same re-voice as fix 1.
3. **Beat 3 (recommended, not blocking): drop the filler `And that's not the wild part.`** It is the same filler the Isak review cut. It adds about 1.3 s before the payoff of a 7.6 s beat. Start the beat with `Mourinho called his eleventh place outrageous.` (say + caption). The reel is 38.5 s, inside the 30-40 s target, so this only tightens it.

## What was checked (all OK)

**Facts and quotes, opened in data/research/ myself:**
- "best midfielder in the world": realmadrid.com press conference (scrape_e138f0b7e65f) "For me, without any doubt, he's the best midfielder in the world."; BBC c893r9kdwl91o (scrape_2950f2a773c5) "without any doubt, the best midfielder in the world"; BBC cmkgdjkr2y70o (scrape_3fc7226339e6). The hook card substring is verbatim in all three.
- "…IT WAS OUTRAGEOUS HE WASN'T AMONG THE TOP TEN.": verbatim in the official realmadrid.com translation ("...that it was outrageous he wasn't among the top ten."). BBC writes "top 10". The card follows the official text and credits the Real Madrid press conference: OK. The spoken paraphrase "called his eleventh place outrageous" is not in quote marks and is fair.
- Ballon d'Or 2026, 11th: ESPN rankings (scrape_fc12a09597fb) "11th: Jude Bellingham"; BBC "Bellingham finished 11th in the 2026 Ballon d'Or".
- 7 World Cup goals: BBC "where he scored seven times"; ESPN (scrape_c86e414f04d4) "he scored seven goals".
- Started on the bench vs PSV on 24 Nov 2026: BBC "came off the bench"; ESPN "Mourinho made a triple substitution -- including the introduction of Bellingham"; the ESPN player page lists PSV Tue 11/24 W 5-1. The card date "24 NOV 2026 · BERNABÉU" matches the official report.
- 0-1 / 1-0 down at half-time: official report "trailing 0-1 at halftime"; BBC "trail 1-0 at half-time"; ESPN "trailed 1-0 at halftime".
- 60th-minute volley with the outside of the boot: ESPN "goal in the 60th minute ... outside of the same foot"; ESPN 50591878 "60th minute ... volley with the outside of his boot"; BBC "50th minute and 10 minutes later ... volley with the outside of his right foot".
- 5-1 final: official ("sealed the 5-1 final score"), BBC and ESPN.
- Mourinho "Today, he has changed how the game was evolving." (beat 2 sub): verbatim in BBC. The official translation words it differently ("he changed the direction of the match"), so this is BBC's version, and BBC is credited. OK.
- "I don't care about the Ballon d'Or, honestly.": verbatim in BBC and ESPN (scrape_3192f46bcd0e). The sub "…something for you, journalists, to vote and create a bit of tension." is verbatim in both.
- 4 goals in last 5 club games: BBC "fourth goal in his past five appearances for Real"; ESPN "fourth goal in his past five club appearances". The card is pinned "TO 24 NOV 2026". Alavés (28 Nov) is still "Next Match" on the ESPN page fetched 17:52 UTC, so "Going into this weekend" is accurate.
- 10 wins in a row: official report "extending their streak to 10 official victories" (one official source, which is allowed).
- 5 from 5 in the Champions League: official ("won all five matches in the competition") and ESPN ("winning all five UCL matches so far").
- Nothing from `rejected` is used ("manage minutes", season totals, family, Vegas, Hey Jude). Nothing from stories.json `never` is used. "Lovely voting." is sarcasm aimed at the vote, backed by the 11th place and the 7 World Cup goals. It is not aimed at Ruiz or any person. Tone is OK.

**Watch it (review_a.jpg, review_b.jpg, frame 0 at full size, stat beat at 10 fps):**
- Frame 0 is the cover. It shows the complete hook card ("BEST MIDFIELDER IN THE WORLD." VOTERS: 11TH.) and the frog. It is not blank.
- No clipped or overlapping text, and no empty cards. Captions are in sync with the card topics throughout. The host is `frog3d` (Inspector Croak).
- Stat counter quirk: the "4 GOALS" counter runs 0 → 2 → 3 → 4 in about 0.4 s at the very start of beat 5, and settles on 4 before "four" is spoken (about 25.8 s). Any "1 GOALS" frame lasts a frame or two in a counting animation. It is not readable as a claim and has no effect on the verdict. If it gets fixed some day, that belongs in the template, not this reel.

**Structure:** beat 1 is a new plain fact, 9 words, not in the hook, with the year on the card. The outro has the side-taking question plus "Follow for the next Scout File". About 85 spoken words.

**Specs:** 1080x1920, H.264 + AAC, 38.57 s (inside the 30-40 s story target and the 45 s cap; format.json max 40 also met). 7 beats. Integrated loudness -14.9 LUFS.

**Caption:** caption.txt exists. First line `"Best midfielder in the world." Voters: 11th.` is 7 words. Every claim is supported. 9 hashtags. The debate question sits in paragraph 3, the same as the earlier Scout Files that passed. If fix 1 changes the hook wording, keep the caption's first line in line with it.
