PASS

Scout Files #16, Harry Maguire. Review round 1, 2026-12-22. No required fixes.

**Facts (checked against story.json and the cached pages)**
- Beat 0 and beat 5: the Arteta quote is verbatim in the BBC live page (`scrape_2652ddf5ea40.json`), including the bracketed words. "Seven clips" is not claimed to be all of Maguire.
- Beat 1: GBP 80m, the captaincy removed in July 2023 and Maguire's Twitter quote are in the ESPN, Guardian and BBC pages. The ellipsis on the card is correct.
- Beat 2: "agreed, he stayed" is in BBC (`scrape_288ecda9208f.json`). ESPN (`scrape_d5b65b0fef3e.json`, 16 Aug 2023) supports the accepted bid, the collapse and his wish to stay.
- Beat 3: 121st minute, 5-4 and 7-6 on aggregate are in Reuters. The Guardian report confirms the added-time header winner.
- Beat 4: 3-2, Gabriel on Maguire and the Fernandes penalty are in the BBC page.
- Nothing from `never` or `rejected`. Host is `frog2d`. The caption has no unsupported claims and ends with the share line before the hashtags.

**"BBC Sport, Sky Sports" credit: accepted**
- There is no cached Sky page on disk today.
- There is a record of the 20 Dec fetch. `data/matches/manchester-united-arsenal-2026-12-20/_overview.md` lists it as `data/research/scrape_0ba37bde6ec7.json` (gitignored, not present here) and says the penalty (Gabriel on Maguire) came from "BBC summary/report; Sky". `insights.json` and `trends.json` in the same folder cite the same Sky URL.
- The Sky wording itself could not be re-read. Every claim on that card is supported by the cached BBC page alone, and the Arteta quote rests on BBC.

**Hook: accepted**
- "Don't touch him" is spoken in the first second, and the name and quote are on the card from frame 0.
- On `voice.wav`, speech ends at 3.04 s (beat end 3.097 s in timing.json), so the tail of "Maguire" is about 0.04 s past the 3 s line. This is not worth a re-voice. 8 words.

**Picture and specs**
- No settled card item is clipped or overlapping. Brief overlaps and the cut-off "7" at about 24.5 s are the pin-in animation.
- The frog's hat covers only empty board. The hook card and CASE OPEN stamp are fully readable.
- 1080x1920, H.264 + AAC, 37.6 s, 7 beats, -14.6 LUFS.

**Optional, not blocking**
- The "7-6" stamp has no "agg" label and could be read as the match score (it was 5-4 on the night). "7-6 AGG" would be clearer if the reel is re-rendered for any other reason.
- The outro beat runs 8.4 s, slightly over the 8 s pacing figure in format.json.
