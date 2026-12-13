# Review: paris-fc-paris-saint-germain-2026-12-12

Verdict: FIX (round 1)

## Fix list

1. Beat 0 (hook card, also the cover frame): the "COASTING?" stamp sits on top of the last line "PARIS FC 6". It clips the bottom of the letters and half-covers the "6", which is half of the payoff number, and it also runs into the presenter's head. This holds for the whole beat, not only during the slam-in. Change: move the stamp below that line or off to the right, or drop the card `size` a step so the four lines end above the stamp. Re-render and confirm "PARIS FC 6" is fully legible in frame 0.
2. Beat 0 (hook timing, `format.json` hook.payoff_within_s = 3): the paradox number lands too late. From `voice.wav` silence gaps: "Eleven clear" 0.05-1.5 s, "Second half: PSG seven shots" about 2.0-3.55 s, "Paris FC six" about 3.9-5.5 s. "Seven" starts near 3.0 s and the 7 v 6 pair is not complete until about 5.5 s. "Eleven clear" is within 3 s, but it is the stakes line, not the surprising number. Word count is 10, which is OK. Change: reorder or shorten so both numbers are spoken by 3 s, for example "Eleven clear. Seven shots to six, second half." Re-run voice. If the producer deliberately keeps this wording as the "learnings (j)" experiment, record the waiver; otherwise it fails rule 3.
3. Caption and beat 1 card (accuracy of the "who won it" framing): the caption says "Torres: 3 shots, no goal, 1.14 xG" and the card shows GOALS "—". It omits that Torres slipped the ball back to Ndjantou for the 42' goal (BBC and Reuters one-two; insights.json worst_player.why and caveats). That is true but one-sided on a "who won it" question. Change: add to the caption "(Torres also set up the second)" in the Torres line. Optionally add the same as a card `sub`.
4. Beat 3 (banter card): the "STEPPED EARLY" stamp overlaps the end of the sub line "Paris FC: 3 league games without a win, still 3rd" (the word "still") once it settles. Change: move the stamp down and right, or shorten the sub to "Paris FC: 3 league games, no win". Note the sub is now unspoken, which is fine because t2 supports it. "Still 3rd" is true at full time (ESPN 7-3-4, 24 pts, Reuters "remain third"), but Reuters says Brest could overtake them later that day. Prefer "3rd on 24 pts at full time" or drop "still 3rd" so the card does not go stale.

## Checks that passed

- Facts. Opened the cached pages and the raw files:
  - BBC (scrape_7d41cfe7d672): "won each of their past 11 league games", 11 points clear, Trapp "former PSG goalkeeper" saved the first penalty but "stepped off his line", the retake, the crossbar, and the 40 v 15 touches in the box.
  - Reuters (scrape_7e3e8ee064df): 35 pts, 11 ahead of Marseille, "three games without a win... remain third on 24 points", the retake because the keeper moved early, and the crossbar.
  - ESPN match page and team stats: Ndjantou 4 shots, 1 SOG, 0.34 xG.
  - shots_espn.json, derived.json (second half PSG 7 shots 0.25 xG, Paris FC 6 shots 0.62 xG; first half 2.43 v 0.47), and Torres 3 shots 1.14 xG.
  - Every card number matches insights.json. The 0.34 for Ndjantou is ESPN's match-leaders figure (derived.json sums to 0.33); the card cites ESPN match leaders, so it is fine.
- Trimmed script. The 'three games, no win' line is gone from beat 3 audio but remains on the card sub and the caption. t2 is strong and the form recount of data/form/6851.json (L, D, L newest first, with W on 22 Nov before them) gives exactly three without a win. The academy line is gone from the script, the card and the caption. The only academy mention left is in insights.json, which is fine.
- Sourcing. Ratings are not used. Best and worst are labelled "Scout's pick". No club-leaning papers are used. Player names match the data. The minutes avoided are those flagged in the caveats; "minute forty-two" (ESPN 42') is used and only the goal minute is cited. The rejected claims (Lyon level, derbies won, academy, Intercontinental Cup) are not used.
- Trends (6b). t1 and t2 are strong, and the 11-game streak, 35 v 24 and 11 points all match. The Marseille share line is correct. No transfer rumours.
- Fan angle (6, 6a). trends.json notes show Reddit was attempted and failed (404). No fan claims are spoken or written.
- Tone and banter. result_context.banter is false, the favourite won, and no favourite lost. The jabs are about football only: "coasting" (7 v 6), the keeper stepping off his line (retake), and Paris FC's no-win run. Each is backed by a number or a sourced fact. No swearing, no red-line content, and no injuries or private life. The laughing beat is present. Trapp as "ex-PSG keeper" is a BBC fact and not a personal attack.
- Share line. It is in the beat 5 voice and is the caption's last line before the hashtags. There are 10 hashtags. The caption's first line has 8 words and the debate question follows.
- Specs. 1080x1920, H.264 plus AAC 44.1 kHz, 37.4 s (inside max 40, but above the 28-35 target, so a trim would help), 6 beats, 71 spoken words (max 110), and -14.8 LUFS (close enough). Pacing: every beat is under 8 s. Frame 0 is the full hook card, not blank.
- Contact sheets (review_a.jpg, review_b.jpg, review_f0.png in out/). There is no empty or clipped card at rest. The transient mid-animation frames (the half-drawn compare card, the "OR TORRES?" slam-in, "STEPPED EA...") resolve, apart from the overlaps above. The captions track the speech.
- Player card overlap (known template behaviour). The presenter's head covers the lower tiles. Goals 1, shots 4 and xG 0.34 stay legible. The "crossbar 1" tile is mostly hidden, but the crossbar is spoken ("a goal, a crossbar, four shots") and is also in the caption, so no important information is lost. Accepted, no fix required.
- Caption first-line rule. config has debate_question_in_caption_first_line true, but the caption first line is the hook (the caption.first_line rule). The question is the second paragraph, which matches the usual convention. No change.

---

# Round 2

Verdict: FIX (round 2, one item left; escalate to the user if the producer wants to waive it)

## Round 1 items re-checked

1. Hook stamp: FIXED. out/f0.png shows no stamp. All four lines ("ELEVEN CLEAR / 2ND HALF SHOTS / PSG 7 / PARIS FC 6") are fully legible and clear of the presenter's head. Frame 0 is the full hook card.
2. Hook payoff timing: NOT FIXED ENOUGH. timing.json has beat-level times only (beat 0 = 0.05-4.94 s), so I used voice.wav silence gaps and the caption word highlights in fresh frames. "Eleven clear" is spoken at about 0.1-1.2 s and "seven" at about 1.6-2.0 s, both inside the 3 s `format.json` hook.payoff_within_s. But "shots" is at about 2.4 s, "Paris FC" at about 3.0-3.4 s and "six" at about 3.6-3.9 s. The surprising part is the 7 v 6 pair (PSG barely out-shooting a team that was 2-0 down), and it is not complete until about 3.9 s, roughly 0.9 s late. The wording is an improvement on round 1 (about 5.5 s then), and word count is 10, which is OK. Change: cut "shots" and "Second half" from the spoken line so that "six" lands by 3 s, e.g. "Eleven clear. Seven shots to six, second half." (the caption already uses this) or "Eleven clear. PSG seven, Paris FC six." Keep "2ND HALF SHOTS" on the card, and re-run voice. If the producer deliberately keeps the current line as the learnings (j) experiment, record that waiver in reel.json `experiment` and the user decides, since this is round 2.
3. Torres set-up: FIXED in the caption ("though he also set up the second (BBC Sport, Reuters)"). Beat 1 framing is acceptable now: the spoken "Three shots, none" reads as shots and goals, the card's GOALS "—" is true, and the caption carries the context. Optional: add "(set up the 2nd)" as a card sub. Not required.
4. Banter card: FIXED. The sub now reads "Paris FC: 3 league games without a win" and the "STEPPED EARLY" stamp sits clear of it (frame at 18.5 s). The sub is supported by t2 and the form recount, and "still 3rd" is gone.

## Rest, quick re-check

- Numbers on cards, say and caption unchanged and match insights.json (11 clear, 7 v 6 second-half shots, 0.25 v 0.62 xG, 2.43 v 0.47, Ndjantou 4 shots / 1 goal / 0.34, Torres 3 shots / 1.14 xG). Names are as in the data. Sources unchanged, no club-leaning papers, nothing from `rejected`.
- Caption: present, last content line is the share line before the hashtags, no unsupported claims.
- Tone and banter: football only, each jab backed by a number or sourced fact, no red lines. Laughing beat present.
- Specs: 1080x1920, H.264 + AAC, 36.77 s (under the 40 s max, but above the 35 s the experiment aimed for), 6 beats, -14.7 LUFS.
- Beat 1 (7.8 s mark) and beat 3 frames are clean, with no clipped or overlapping text. Captions track the speech.
