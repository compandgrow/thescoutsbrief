PASS

Reviewer, round 2, Fri 2026-12-04. I re-checked the re-render of out/reel.mp4 (38.83 s) against the round-1 list.
- Sheets: out/review_a.jpg and out/review_b.jpg, regenerated.
- Close-up frames: 0, 2.6, 2.9, 3.0, 3.2, 3.9, 6.4, 10.8, 13.4, 14.0, 14.6, 15.8, 18.0, 20.4, 22.5, 26, 28, 30.5, 33 and 37.5 s.
- Audio: silencedetect and 50 ms RMS on audio/voice.wav.

## Round-1 fixes, verified
1. **Hook (beat 0).**
   - Script: "Enzo Fernández, booed by his own fans, then £125 million." That is 9 words as written; TTS speaks the fee as "a hundred and twenty-five million".
   - Voice timing: "Enzo Fernández" 0.06-1.12 s, "booed by his own fans" 1.22-2.45 s, "then" about 2.55 s, and the fee starts at about 2.85 s and ends at 4.38 s.
   - On the kinetic card, £125M slams in at about 2.85-2.9 s (frame 2.9 s). Both land within 3 s.
   - Frame 0 (the cover) shows the full payoff. The beat caption now matches the voice ("£125 million").
   - Tempo 1.15 is pitch-preserving atempo, giving about 3.0 words/s against about 2.6 elsewhere. That is brisk but in normal range. I can't hear audio, so a quick human listen to the first 4 s is optional.
2. **Beat 2.**
   - Voice: "City? Two goals in his last two games." Caption: "City? 2 goals in his last 2 games."
   - Board note: "2 / His goals, last 2 games". It lands at about 14.4 s, as "Two goals" is spoken (voice 14.06-16.21 s).
   - Sources: Guardian 316c19a98563 (29 Nov) and adfc0ae02a4d (2 Dec), plus BBC caa73c50cee2 ("goalscorers in both of those games").
3. **Frog's hat.** The hat now sits below the board's bottom edge. The £125M note ("BANKED BY CHELSEA") and the quote credit are fully readable at 13.4, 18, 20.4, 22.5, 28 and 30.5 s.
4. **Left edge.** The pan is clamped. £107M and £125M are fully inside the frame at every checked time from 6.4 to 30.5 s.
5. **Overlaps.**
   - The DROPPED clip, £107M note and "2" note no longer touch.
   - REUNITED now sits off the £125M figure.
   - Known leftover: from 25.5 to 31.4 s (beat 4) the stamp partly covers the MISSED head and the "2" note label. Accepted. The stamp is the twist overlay and lands after every item has had its own clear screen time ("2" from 14.4 s, MISSED from about 19.2 s). The covered items are not what beat 4 talks about, and the key numbers £107M and £125M stay clear.
6. **Quote credit.** It now reads "Liam Rosenior, then Chelsea coach · Apr 2026". The quote "…a line was crossed…" is verbatim in Sky 109da864b1cf and Guardian 86628872e0e8.
7. **caption.txt.** "Send this to a Chelsea fan." is now the last line before the hashtags.

## Re-confirmed
- **Facts.** Every fact matches the cached pages (round-1 list): booed (Guardian, BBC), £125m on deadline day (BBC, Sky, Guardian), £107m in Jan 2023, vice-captain, dropped for two games (Port Vale, then City), Madrid, and Maresca at City.
- **Rejected claims and outlets.** Nothing from `rejected` is used. No club-leaning outlets are used.
- **Tone.** "Who won this divorce?" and "Foreshadowing" are within tone; neither breaks the `never` list.
- **Host and outro.** The host is frog2d. The outro has the two-sided question and the share line.
- **Specs.** 1080x1920, H.264 + AAC, 38.83 s (max 40), 6 beats, -14.8 LUFS.

## Note (not blocking)
The opt-in engine and template changes (voice `max_pause`/`tempo`, card `word_at`/`stamp_at`, note `size`, pan clamp) were committed by the producer in c34edd7.
