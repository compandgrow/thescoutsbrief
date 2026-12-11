PASS

# Round 2 (2026-12-11): PASS

I re-reviewed the new out/reel.mp4 (38.80 s). I remade out/review_a.jpg, out/review_b.jpg and out/review_f0.jpg. I added out/review_18_27.jpg (1 fps, 18-27 s) and out/review_board.jpg (the full board at 25.8 s), and read them all.

Both round-1 fixes are done. Nothing new is blocking.

1. **Fix 1 (order of events) done.**
   - Beat 4's `say` and `caption` now read "Days before that, he scored the winner against Deportivo, and said sorry. 'It was a mistake.'"
   - That matches the sources: the winner and apology were on Sat 24 Oct (BBC, Guardian/Reuters), and the fine was on Tue 27 Oct.
   - Beat 4 now runs 19.38-26.16 s (timing.json).
   - The quote card pins at about 24.3 s (`at` 4.9). The subtitle shows "'IT WAS A MISTAKE.'" at about 25 s, so the card lands just before the line is spoken and stays on screen for about 1.9 s before the cut.
2. **Fix 2 (board overlap) done.**
   - The clipping's `sub` line is gone, and the clipping text "Playing for Barça, he said. Atlético refused to sell." is fully readable.
   - The €602 note and the quote card are at y 250. They only touch paper edges, as pinned notes do, and cover no text.
   - The FINED stamp (x 375, y 265) sits between the €602 note and the quote card without covering either.
   - The presenter's hat sits below all the items.

Re-checked from the full checklist:
- Frame 0 is unchanged: it shows the full "ATLÉTICO'S STRIKER. HIS DREAM: BARÇA." with the name in the kicker and pill.
- The hook still ends at 2.97 s.
- 1080x1920, H.264 + AAC.
- 38.80 s. That is inside the format max of 40 s and the stories max of 45 s.
- 7 beats and 84 spoken words.
- Integrated loudness -14.7 LUFS.
- The caption is unchanged and still ends with the share line.
- No new facts or quotes were added. Everything else in round 1 still stands.

Not committed, not posted.

---

FIX (round 1, resolved)

# Review: story-julian-alvarez-2026-12-11 (Scout Files #14, Julián Álvarez), round 1

Reviewed 2026-12-11. I checked reel.json, caption.txt, timing.json and out/reel.mp4 against data/stories/julian-alvarez-2026-12-11/story.json and the cached pages in data/research/. I made out/review_a.jpg (fps 2), out/review_b.jpg (fps 1/4), out/review_f0.jpg (frame 0) and out/review_board.jpg (the full board at 24.5 s), and read them.

Two fixes are needed. Everything else passes.

## Fixes

1. **Beat 4 puts events in the wrong order.** The line "Then he scored the winner against Deportivo, and said sorry" comes straight after the fine beat. That tells viewers the winner and the apology came after the fine. They came before it.
   - BBC (scrape_1cc86378bb43) and Guardian/Reuters (scrape_fe90b879ff91) both put the Deportivo winner and the apology on "Saturday" (24 Oct). The fine was announced on Tuesday 27 Oct.
   - **Change:** in beat 4, change both `say` and `caption` to "Days before that, he scored the winner against Deportivo, and said sorry. 'It was a mistake.'" A shorter alternative is "He'd already scored the winner against Deportivo, and said sorry. 'It was a mistake.'"
   - Re-voice beat 4, then update the board `at` value for the quote item (beat 4) so the quote still lands as "It was a mistake" is spoken.
2. **Two board items overlap (beats 3-4).** The €602 note (item 3, y 235) covers the bottom of the 'FULFIL HIS DREAM' clipping (item 0). That hides the clipping's source line "SUMMER 2026 · BBC, REUTERS, ESPN": only a sliver of it shows at 24.5 s. Motion v2 requires no overlapping items.
   - **Change:** move row 2 down. Set the €602 note, the FINED stamp and the quote card to about y 275, 300 and 275. Alternatively, shorten the clipping so it ends above y 235, for example by dropping its `sub` line.
   - Re-render and check that the quote card still clears the presenter's hat and the 2030 note.

## Checks that passed

- **Facts.** Every fact is in story.json and confirmed in the cached pages:
  - €602 (£503) Spanish FA fine: BBC 1cc86378bb43 and Guardian/Reuters fe90b879ff91.
  - Contract to June 2030: BBC and Guardian.
  - Booed by his own fans this season: BBC ("frequently been booed by his own supporters") and Guardian ("Frequently booed by the home fans").
  - "Atlético refused to sell": ESPN 619c9851b4a4 ("refused to let their star player go"). The BBC and Guardian confirm that he stayed.
  - Two 2-1 wins since:
    - 8 Nov, away: ESPN ("two goals for Fermín López sealed a 2-1 comeback win") and the BBC team page 197c2ae015b2 ("Fermin double seals Barcelona's comeback win at Atleti", posted 8 November).
    - 2 Dec, at home: BBC match page 2732674b7358 (Barcelona 2, Atlético Madrid 1) and the ESPN team page 4e7f834b6680 ("Barcelona downs Atlético Madrid 2-1 at home").
  - Nothing from `rejected` is used: no £81.5m fee, no goal tallies, no Raphinha figures, no Reddit claims.
- **Quotes.**
  - "It was a mistake. I understand why the fans are angry." is verbatim in both the BBC and the Guardian. It is cut at a sentence boundary.
  - "That's in the past." is verbatim from ESPN ("I don't want to talk about Julián -- that's in the past."). The ESPN article says "originally published in Spanish and has been translated". The stat card's source line credits "ESPN (Flick quote translated)". That is correct.
  - "Fulfil his dream" appears only as the clipping headline, a 3-word reported phrase in single quotes. It is followed by the paraphrase "Playing for Barça, he said." It is never shown or spoken as a full direct quote, and the voice never quotes it. The hook paraphrases it ("His dream? Barcelona."). Both outlets report the phrase verbatim ("fulfil his dream" in BBC; "wanted to fulfil his dream" in the Guardian).
- **Hook.**
  - "Atlético's striker. His dream? Barcelona." is 6 words and ends at 2.97 s (timing.json). That is inside 3 s.
  - Frame 0 shows the full card "ATLÉTICO'S STRIKER. HIS DREAM: BARÇA." with nothing clipped.
  - The name is not spoken. It is on screen from frame 0, in the kicker "SCOUT FILES #14 · JULIÁN ÁLVAREZ" and in the pill. The stories.json cold_open note asks for "player name + contrast". This follows the user's 3-Dec structure ("name on the card"), and the round-2 Declan Rice review PASSed it the same way. Accepted.
  - The contrast is a clear open loop.
- **Never list and red lines.** There is nothing on private life, health, legal matters or rumours. Nobody is called a fraud, cheat or liar, and nothing is framed as "exposed". The jabs are about football and backed by sources: the €602 fine, and "Beaten Atlético twice since". There is no swearing.
- **Host.** `presenter: frog2d`.
- **Board, apart from fix 2.** Items are pinned as each is said, and the FINED stamp lands on the twist. The quote card is visible about 1 s before the cut to the stat card. The stat card briefly counts up from 0 to 2, which is fine.
- **Outro and share line.**
  - The outro asks "Forgive him, or never?" at 30.5 s and repeats the beat 2 question.
  - The script has "Send this to an Atlético fan". caption.txt's last line before the hashtags is "Send this to an Atlético fan."
- **Specs.**
  - 1080x1920, H.264 + AAC.
  - 37.63 s. That is inside the stories target of 30-40 s and the 45 s max, and inside the format max of 40 s.
  - 7 beats and 82 spoken words.
  - Integrated loudness -14.7 LUFS.
- **Caption.** Every claim in it is supported. It has 8 hashtags.

Not committed, not posted.
