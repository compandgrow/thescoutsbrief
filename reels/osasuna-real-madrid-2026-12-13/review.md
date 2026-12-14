PASS (round 0 fixes applied by producer before final render: hook stamp overlap, player card 4th stat hidden behind presenter)

Checked
1. Facts: hook 10 v 0 shots on goal, 29 v 7 shots, 61 v 13 touches in box (data/research/scrape_10b9f18ea69e.json ESPN team stats); Guler 8 shots / 3 SOG / 0.98 xG and Herrera 5 saves / 10 SOGA / 4.01 xGC (scrape_316d05d5bece.json Match Leaders); half splits (1 v 4 goals, 4 v 6 on target, 1.34 v 2.67 xG) recomputed from shots_espn.json via analysis.py; Barcelona 48 v Madrid 40, both 17 played, in ESPN and BBC tables (scrape_316d05d5bece.json, scrape_31cdba10cd33.json). Names match source. xG shown as 4.00 (ESPN page), not the 4.01 shot-map sum.
2. Watched: frame 0 shows the payoff (kinetic card builds as spoken, 10 v 0 on screen by ~2.5 s); no clipped text on sheets; emotions match beats.
3. Hook: 10 words (limit 10), payoff spoken within 3 s, whole numbers, no xG.
4. Tone: jabs are about Osasuna numbers (0 on target, 13 touches), no red lines, no swearing. No banter flag set (Osasuna not a rival); the favourite won.
5. Trend step: trends.json exists; Reddit attempted (404, noted). Only t1 (medium: two table pages) used. No fan-opinion claims.
6. Specs: 1080x1920 H.264 + AAC, 35.07 s (max 40), 6 beats, -14.6 LUFS.
7. Caption: exists, first line is the hook, share line last before hashtags, numbers match insights.json/trends.json.
Notes (not blocking): no ESPN commentary cached, so no goal/assist descriptions are claimed. Voice: IndexTTS (not Echo fallback). Best player is Scout's pick (no ratings on web path).
