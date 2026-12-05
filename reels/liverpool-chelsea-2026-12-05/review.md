PASS

Reviewer verdict for liverpool-chelsea-2026-12-05 (CHE 3-0 LIV), round 2.

## Round 2

The round 1 fix has been applied and checked.

- **Change made:** on the Beat 2 card, the MINUTES row now reads `"fa": "60'"` / `"fb": "64'"`. Nothing else in reel.json changed: the `say` text is identical and timing.json is unchanged (36.757 s).
- **Layout:** I checked the frame at 13 s at full resolution. "60'" and "64'" now sit inside the card padding, lined up with the BARCOLA/ISAK headers and the 30/15 touches. Nothing overflows or is clipped.
- **Facts:** both values are correct. Barcola's red came at 60' (BBC line-ups: two yellow cards at 60 minutes). Isak was replaced by Koumas at 64' (ESPN substitutions, BBC line-ups).
- **Full pass:** I rebuilt review_a.jpg and review_b.jpg and re-read them.
  - Frame 0 is still the full hook card (10 V 2 / ON TARGET / LIV'S 2ND: 75' / WAITING...).
  - Every card is readable, with no clipped or overlapping text.
  - Subtitles stay in sync with the cards.
  - Emotions are right on every beat (laughing on the banter beat).
- **Specs:** 1080x1920, H.264 at 30 fps, AAC audio, 36.77 s long, -14.7 LUFS integrated.

## Round 1 fix list (resolved)

1. ~~Beat 2 compare card: "64 (subbed)" overflowed the value column onto the card border.~~ Fixed in round 2.

## Notes (not blocking)

- Beat 1 compare card: reel.json sets `"sub": "Barcola sent off 60'"`, but the compare template does not render `sub`, so it is not on screen. This is factually harmless because the kicker says "(BEFORE THE RED)". Drop the field, or move it into the kicker if you want it visible.
- Duration is 36.77 s. That is inside `duration_s.max` 40 but above the 28-35 s target and the experiment's "about 30 s" aim.
- Beat 1 (proof) uses total shots (13 v 6) after a shots-on-target hook. That is close to "another count of the hook's own measure", but it answers the red-card excuse, which is a listed reason type. Accepted.

## What I verified (round 1, still valid: no facts changed)

**Facts.** I opened the cached source pages myself.

- **Hook, 10 v 2 on target.** ESPN team stats (scrape_0265db29a5c4) has "10Shots on Goal2" (CHE first). The ESPN match page has Alisson "10 SOGA" and Martínez "2 SOGA" (scrape_271b4c434b03).
- **Hook, Liverpool's 2nd on target at 75'.** I parsed the ESPN shot map in scrape_271b4c434b03 myself (32 shots). Liverpool's only Saved or Goal shots are #1 Wirtz 1' and #25 Szoboszlai 75' (0.04 xG). ESPN commentary (scrape_649313caf2b1) at 75' says "straight at Martinez, who makes a comfortable save".
- **Before the red: 1-0, 13 shots to 6.** My recount from the cached shot map, minutes under 60, gives CHE 13 shots and 1 goal (Caicedo 17'), LIV 6 shots. This matches derived.json CHE_11v11_0_59 / LIV_11v11_0_59. There were no shots between 46' and 59'.
- **Barcola.** ESPN player stats (scrape_6b08069d8d63) shows 30 touches (xG 0.03). BBC line-ups (scrape_1989ade5076d) show "Two Yellow Cards at 60 minutes". So minutes = 60 and he was off at 60'.
- **Isak.** ESPN player stats shows 15 touches and 0.02 xG. He was replaced by Koumas at 64' (ESPN subs and BBC line-ups), so 64 minutes.
- **Yellows at 52' and 60'.** The Guardian (scrape_65fd2fe361d1) has "52 min ... kicks a replacement ball away in frustration and is booked" and "60 min: Bradley Barcola is sent off!". BBC has "two yellow cards in eight second-half minutes. His first booking was for kicking a spare ball away". So "the second, eight minutes later" is correct.
- **Caicedo.** ESPN player stats shows TCH 90, G 1, A 1, DINT 9. ESPN Match Leaders shows Accurate Passes "61 / 70 PASS" and Defensive Interventions 9. BBC confirms "Captain Moises Caicedo" and "M. Caicedo(c)", which supports "Captain's afternoon".
- **Caption.**
  - xG 2.73 v 0.65 (ESPN match page) is correct.
  - "1st minute (Wirtz) and 75th (Szoboszlai)" is correct.
  - "13 shots to 6" is correct.
  - "Spare ball" is in BBC and the Guardian.
  - Emegha 82' and Estêvão 87' are both subs (ESPN header and line-ups).
  - "Best performance under Xabi Alonso" is in ESPN/PA (scrape_abaad07882ac). This is talking point t2 (strong). "Against his old club" is in the Guardian and BBC.
- There are no form, streak or fan-opinion claims in the reel or caption. The form files 363 and 364 were checked but are not used. Nothing is taken from `rejected`. Player names are spelled as in the data.
- **The producer's trims are fine.** Dropping the xG row from the Barcola/Isak card leaves accurate rows (60/64 minutes, 30/15 touches). The shortened banter sub "Yellows: 52' & 60'" is accurate.

**Hook.**

- Silence detection on voice.wav: "Ten shots on target to two." ends at 2.04 s, within payoff_within_s 3.
- The hook line is 10 words, within max_words 10.
- Frame 0 is the full kinetic hook card ("10 V 2 / ON TARGET / LIV'S 2ND: 75'" plus the "WAITING..." stamp), so the cover is not blank.
- The kinetic words land as they are spoken, and every line fits the frame.

**Watched it.**

- I made review_a.jpg (2 fps) and review_b.jpg (1 frame per 4 s) and pulled full-resolution crops.
- Subtitles stay in sync with the card topics.
- Emotions fit each beat: smug or shocked on the hook, laughing (with a tear) on the banter beat.
- There are no empty cards apart from the about 0.3 s transitions.
- The only layout defect is fix 1.

**Tone, banter and red lines.**

- `result_context.banter` is true and the reel has a laughing banter beat.
- There are 3 jabs, each backed by a number: the "WAITING..." stamp (75'), the spare-ball booking (52'/60'), and "the Liverpool fan blaming the red card" (13 v 6 before the red).
- All jabs are about on-pitch football. There is no swearing and no tragedy, injury, family or private-life content.
- The share CTA is spoken in the outro and is the caption's last line before the hashtags.

**Trends.**

- trends.json exists, and its fan_buzz status records the Reddit attempt (404s).
- The reel uses t1 and t2, both strong. No fan-opinion lines are used.

**Specs.**

- 1080x1920, H.264 yuv420p at 30 fps, AAC 44.1 kHz stereo.
- Duration 36.77 s (max 40).
- 6 beats (allowed 5-8). The longest beat is 7.4 s (limit 8).
- 72 spoken words (limit 110).
- Integrated loudness -14.7 LUFS, LRA 2.1.

**Caption.**

- The first line has 8 words and includes the "Barcola or Isak?" question.
- 10 hashtags (allowed 6-10).
