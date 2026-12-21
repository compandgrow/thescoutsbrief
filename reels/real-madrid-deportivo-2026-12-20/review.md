# Review: real-madrid-deportivo-2026-12-20

PASS

Checks (round 0, no FIX needed after producer self-fixes)
- Facts: Mourinho quote verbatim in data/research/scrape_e2ed27e77dbe.json; xG 3.12/1.23, xGOT 0.52, shots 14/14, SOT 7/6 in derived.json and BBC/ESPN scrapes; big chances 0/4 in scrape_6d7847ac3407.json; Courtois 7 saves, Mbappe 1.63 xG, 28th birthday (two goals, an assist) in scrape_f14e17780157.json; Barcelona 18 played / 17 W / 1 L / 51 pts and "within eight points" in scrape_87298a876d11.json; "11 points behind" in scrape_49c41bfa2e69.json. Sources credit BBC/ESPN/realmadrid.com; no club-leaning paper used. Mbappe goals/assist/xG match insights.json. Best player labelled Scout's pick (no ratings on web path).
- Hook: kinetic card, payoff (3-0) in first frame and spoken at ~2 s, 7 words. Words auto-timed (no word_at), cover frame shows full text.
- Tone/banter: banter false, no insults; one jab at Deportivo's 7 SOT = 0.52 xG, backed by number. Share CTA in beat 2 and last caption line.
- Trends: t1, t2, t3 all in trends.json (strong/medium). trends.json exists with Reddit-unreachable note; no fan claims in the reel.
- Specs: 1080x1920 H.264 + AAC, 31.1 s (target 28-35), 6 beats, -14.7 LUFS.
- Sheets review_a.jpg / review_b.jpg: no clipped text, no empty cards, captions match cards.

Remaining concerns (non-blocking)
- Gap card counts down 11 -> 8, so a "7" is visible for a few frames mid-animation.
- Barca "17 wins, 1 defeat" is league-only; card does not say so explicitly.
- BBC pre-match article was truncated; the 11-point sentence was read in the scrape.
