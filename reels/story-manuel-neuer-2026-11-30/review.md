# Review: story-manuel-neuer-2026-11-30 (Scout Files #10)

**Verdict: FIX** (round 1)

## Required fixes

1. **Beat 2 voice/caption (`say` + `caption`)**: "He was a Schalke fan, and said so. Bayern's hardcore fans weren't having it." rests on ESPN only. Only ESPN says he was a Schalke fan ("self-confessed Schalke nut", the "Schalker too" quote) and that the objectors were the "hardcore fans" (Schickeria). The Guardian says only "because of his ties with Schalke". Replace with wording that both outlets support, e.g.
   `say`/`caption`: "The problem? His Schalke ties. Bayern's own fans weren't having it."
2. **Beat 2 quote card**:
   - `source` says "ESPN, The Guardian", but the quote is in ESPN only. Change `source` to "ESPN".
   - `config/stories.json` requires quotes to have who/when/where, and the card has no "when". ESPN gives no date, so the only "when" the source supports is that he was Schalke's keeper ("as your goalkeeper"). Change `who` to "Manuel Neuer to Schalke fans, while Schalke's keeper (via ESPN, 2017)". If that does not fit, drop the quote and use a chapter card: "CHAPTER 2" / "HIS *SCHALKE* TIES." with source "The Guardian, ESPN".
3. **Beat 1 card `sub`**: "At Schalke since he was five" is in the Guardian only ("the club he joined as a five-year-old"). ESPN says only "20 years ... with his hometown club", and you can work out age five from that, but ESPN does not state it. Change `sub` to "Schalke's hometown boy, 20 years at the club" or "Came through Schalke's youth teams". Alternatively remove the `sub`. (The voice line "Schalke's own academy keeper. Bayern signed him anyway." is OK: Guardian youth-team detail + ESPN "learning his trade with his hometown club" + the 2011 signing in BBC/Reuters/ESPN.)
4. **Caption line 2**: "A Schalke boy, and a Schalke fan, in Bayern's goal." "Schalke fan" is ESPN only (same issue as fix 1). Change to "A Schalke boy in Bayern's goal."
5. **Beat 4 voice/caption**: "this weekend he said he expects to retire this summer."
   - "this summer", said on 30 Nov, sounds like the summer just gone. Both sources say "at the end of this season" (quote: "in the summer").
   - "this weekend" is stated only by Reuters ("at a fan forum on Sunday"). BBC gives no day and only says he "told Sky Sports Germany".

   Change `say` to "Now he's forty, and he says he expects to retire at the end of the season." and the `caption` to "Now he's 40, and he says he expects to retire at the end of the season." The card kicker "29 NOV 2026" can stay, because both BBC and Reuters reported it that day. Re-render the voice/lip-sync for beats 2 and 4 and recheck the duration (it must stay ≤ 45 s, target 30-40).

## Fact check (cached pages opened: Guardian scrape_81a5f1a26b75, ESPN scrape_a6cbbdbfe94a, BBC scrape_76f1be61276a, Reuters scrape_63ab8036b3c4)
| Claim | Where | Sources | OK? |
|---|---|---|---|
| Bayern fans held "Koan Neuer" / "No Neuer" signs against him | hook say + card, outro, caption | Guardian ("whole section holding up signs ... Koan Neuer – No Neuer"), ESPN ("KOAN NEUER -- No Neuer posters") | yes |
| 13 Bundesliga titles in his time | hook say, beat 3, card, outro | BBC, Reuters | yes |
| Neuer expects to retire (kicker) | hook card | BBC, Reuters | yes |
| Schalke's own academy/home-grown keeper | beat 1 say | Guardian (joined age 5, youth-team GK coach), ESPN (20 yrs at hometown club) | yes |
| Joined Bayern 2011 from Schalke, despite fans | beat 1 say + card | BBC, Reuters, ESPN, Guardian | yes |
| At Schalke since five | beat 1 card sub | Guardian only | **no (fix 3)** |
| He was a Schalke fan, and said so; "hardcore fans" | beat 2 say | ESPN only | **no (fix 1)** |
| "…you could say I'm a Schalker too." | beat 2 card | ESPN, verbatim; no when/where | **fix 2** |
| 2 Champions Leagues | beat 3, outro | BBC, Reuters | yes |
| 2014 World Cup + Golden Glove | beat 3 card | BBC, Reuters | yes |
| Age 40 | beat 4 | BBC, Reuters | yes |
| "this weekend" | beat 4 say | Reuters only | **no (fix 5)** |
| Quote "I assume that things won't continue for me in the summer." to Sky Sports Germany | beat 4 card | BBC, Reuters, verbatim | yes |
| Contract to June 2027 | beat 4 card | BBC, Reuters | yes |
| "Their own supporters didn't want him." | caption | Guardian, ESPN | yes |
| "Schalke fan" | caption | ESPN only | **no (fix 4)** |

- Nothing from `rejected` is used: no 6,000, no Rummenigge, no booing, no fee, no Urbig, no injury, no private life. Nothing from `never` is used: the injury is kept out of the voice and nothing is mocking. "Good job nobody listened" is mild banter about the fans' call and is OK.
- All four outlets are in `research.trusted_domains`.

## Scout Files checks
- `presenter: frog3d`, `series: scout-files`, music noir. The 3D frog host is visible in every frame.
- Hook: "Bayern fans held signs: No Neuer. Thirteen league titles later…" has 10 words. Voice silencedetect: "No Neuer" is spoken 2.07-2.73 s, so the payoff comes within 3 s. The first frame (cover) shows the KOAN NEUER card. It is a contradiction hook. OK.
- Setup (beat 1) is 10 words and a new fact (he was Schalke's own), not a re-say of the hook. OK.
- Outro has a debate question + "Follow for the next Scout File". OK.
- #10 numbering is consistent with `data/stories/state.json` (9 done).

## Watch + specs
- review_a.jpg / review_b.jpg / review_first.jpg checked. I found no clipped or overlapping text and no empty cards. Captions are in sync with the cards, the emotions fit each beat, and the cover is not blank.
- 1080x1920, H.264 + AAC 44.1 kHz stereo, 30 fps, 38.13 s (story target 30-40, max 45), 6 beats.
- Loudness -15.0 LUFS integrated, true peak -0.4 dBFS. This is close to the -14 target and acceptable.
- I can't listen to the audio. The IndexTTS `jobs.json` texts match the `say` lines exactly.

## Advisory (not blocking)
- Learnings ("Freshness"): this week's news (the retirement) is only on the hook card kicker, not in the spoken hook. Consider it in a future reel. It is not required for this one.

---

# Round 2

**Verdict: PASS**

I checked each fix myself in reel.json, caption.txt, timing.json, the IndexTTS jobs and fresh frames from the new out/reel.mp4 (rendered 18:35 UTC, after the reel.json/voice changes at 18:19-18:21).

| # | Fix | Now | Verified |
|---|---|---|---|
| 1 | Beat 2 voice/caption, ESPN-only "Schalke fan" / "hardcore fans" | `say` and `caption`: "The problem? His Schalke ties. Bayern's own fans weren't having it." (Guardian "ties with Schalke" + ESPN). The regenerated TTS job text matches, and the frames show "THE PROBLEM? HIS SCHALKE" / "TIES. BAYERN'S OWN FANS". | yes |
| 2 | Quote card source and when/where | `source`: "ESPN". `who`: "Manuel Neuer to Schalke fans, while Schalke's keeper (via ESPN, 2017)". The frame shows both on two lines, not clipped. The quote is still word for word ("…you could say I'm a Schalker too."). | yes |
| 3 | Beat 1 sub "since he was five" (Guardian only) | `sub`: "Came through Schalke's youth teams" (Guardian youth-team goalkeepers / Matuschak + ESPN "20 years learning his trade with his hometown club"). Shown in the frame. | yes |
| 4 | Caption "Schalke fan" | caption.txt line 2 is now "A Schalke boy in Bayern's goal." The rest is unchanged and supported. | yes |
| 5 | Beat 4 "this weekend" / "this summer" | `say`: "Now he's forty, and he says he expects to retire at the end of the season." `caption` is the same with "40" (BBC + Reuters: "at the end of this season"). The TTS job text matches, and the frames show "HE SAYS HE EXPECTS" / "END OF THE SEASON." The kicker "29 NOV 2026" stays as the report date (BBC and Reuters). | yes |

Re-check of what changed:
- **Timing:** timing.json gives 36.067 s. Beat 2 now runs 10.25-15.18 and beat 4 runs 23.34-28.23. Voice silencedetect lines up with these beat boundaries. The ending is clean: beat 4's speech ends at 28.18 s and the outro card switches in the gap (frames 26.8-28.4 s checked).
- **Hook:** unchanged. "No Neuer" is still spoken at 2.07-2.73 s, and the cover frame is still the KOAN NEUER card.
- **Specs:** 1080x1920, H.264 + AAC, 30 fps, 36.10 s (target 30-40, max 45), 6 beats. Integrated loudness -15.0 LUFS (same as round 1).
- **Frames:** in review2_b.jpg and the r2_*.jpg spot frames, the frog host is present throughout. There is no clipped or overlapping text and no empty card, and the captions are in sync.
- **New issues:** none. Every remaining claim in the voice, cards and caption is backed by 2 trusted outlets, or for the two quotes is word for word with who/when/where. Nothing from `rejected` or `never` is used.

The advisory from round 1 (put the retirement news in the spoken hook) still stands. It is not blocking.
