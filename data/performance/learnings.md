# What works on @thescoutbrief
Updated 2026-12-30 · 84 reels reviewed (66 `match`, 18 `scout-files`) · confidence: high for match reels (15+), medium for Scout Files
Older review-by-review notes are in the `*.review.md` files and in git history.

## Rules (strongest evidence first)
- **Match hook: a surprising paradox, the same whole-number measure for both clubs, two clauses, at most 8 words and about 4 s. No xG or any decimal, spoken or on the cover. Streaks, records and table gaps go on the card or in beat 1.** Evidence: real-madrid-arsenal 47.1%, chelsea-manchester-city 47% v xG-led hooks (median 60.9%, 5 reels), osasuna-real-madrid three clauses 63.3%, real-madrid-deportivo (expected result, no paradox) 69.6%, aston-villa-chelsea (19 v 8 shots paradox) 45%. A plain unwanted record also works: united-forest ("92nd of 92", 10 words) 41.3%, beat 1 against the winner, held 8.19 s (ratio 0.282); 1 reel, low confidence. Confidence: high (paradox)
- **Keep match reels at 35 s or less.** Evidence: 43 reels up to 35.5 s hold ratio 0.215 v 0.188 for 23 longer ones; united-arsenal ran 36.8 s and its share line at 24.6 s came after the average viewer had left (8.33 s). Confidence: high
- **Beat 1 is new information that keeps the hook's question open: at most 8 words, no spoken decimal, never a re-count of the hook's measure or an excuse for the result.** Evidence: hertha-bayern held 10.11 s and psg-toulouse 11.79 s; real-madrid-real-avila (6.67 s) and real-madrid-deportivo (4.3 s) lost viewers inside a spoken xG. Confidence: medium
- **When the hook holds, make the two-name question beat 1, with one whole number per name, starting by about 5 s.** Evidence: slavia-bayern 11.12 s, psg-villa 11.67 s, leipzig-united 8.0 s, villa-chelsea 9.03 s; 0 comments on all four, so it helps holding only. Confidence: medium (holding), low (comments)
- **Post match reels the night of the match (about 01 UTC), not the next evening.** Evidence: 50 reels at 01-02 UTC: reach 134.5, ratio 0.217; 13 at 19-20 UTC: reach 119, ratio 0.181 (lateness and slot are mixed up). Confidence: medium
- **When the favourite loses, use one clean measure for both clubs or a broken record, no gloating.** Evidence: newcastle-united 41.6% skip v alaves-real-madrid (one club's half) 65.7%, manchester-united-chelsea (decimals) 66.9%. Confidence: medium
- **Scout Files: the spoken hook is a contradiction or open loop, never the full outcome; beat 1 is one plain new conflict of at most 12 words.** Evidence: manuel-neuer 41.1%, neymar 41.7% v raphinha 64.6%, ter-stegen 68.8%; enzo-fernandez beat 1 held 11.88 s, declan-rice (known fee) 6.95 s; eberechi-eze open loop 47.1% skip, 7.83 s, left during the backstory before the payoff; donnarumma contradiction 39.6% skip (series best), 11.88 s; marcus-rashford 41.3%, but left at 7.72 s in the loans backstory (beat 2), so make beat 2 the newest event. Confidence: medium
- **Scout Files: ask the two-sided question inside beat 1 (before 6 s), with a number for each side, on a fallout people take sides on.** Evidence: questions at about 30 s were never reached; rice and alvarez left before theirs (9.4 s, 7.7 s); isak's two-sided fallout got 3 of the series' 3 shares; donnarumma asked by 5.7 s and held 11.88 s but got 0 comments, so it may help holding, not comments. Confidence: low

## Experiments to run next
- Content-type rotation r1 (config/experiments.json). Medians so far, 1 reel each, no winner before 3 per type. record_crisis (united-arsenal): 0 shares+saves/1k, 0 follows, 0 comments, ratio 0.231. quote_first (madrid-deportivo): 0, 0, 0, 0.139. didnt_see (villa-chelsea): 0, 0, 0, 0.273. stats_control (united-forest, a money_output fallback with a record hook): 0 shares+saves/1k, 0 follows, 0 comments, ratio 0.282. money_output: not reviewed yet. Nearest control reference is all v7 match reels (26, includes these): median 0.0/1k, ratio 0.212.
- quote_first: use a quote only if the result or a number contradicts it; otherwise fall back. Judge on skip below 55%.
- record_crisis: lead with "first since <year>". Judge on skip below 50% and at least 1 share or save.
- Share line: 0 shares on 26 v7 match reels (2 saves). Decision for the user: drop it, or move it to where viewers still are. Format v7 is not changed while the content-type test runs.

## Channel baseline
2026-12-30 (`performance.py table`, 84 reels): views 138.5 · reach 125.5 · avg watch 6.91 s · ratio 0.202 · skip 53.9% · shares+saves 0.0/1k.
`match` (66): views 147.5 · reach 134.5 · avg watch 6.84 s · ratio 0.208 · skip 54.1%.
`scout-files` (18): views 128.5 · reach 114 · avg watch 6.96 s · ratio 0.174 · skip 50.0% · follows 0.
Format v7 match (26): views 127.5 · reach 116.5 · avg watch 7.38 s · ratio 0.212 · skip 52.15%. Format v6 (4): skip 46.2% · 8.58 s · ratio 0.232.
