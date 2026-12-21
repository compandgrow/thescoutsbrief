# Deportivo 0-3 Real Madrid — LaLiga, Sunday 20 Dec 2026 (ESPN 401882763)
Slug: real-madrid-deportivo-2026-12-20. Venue: Riazor. Referee: Javier Alberola Rojas (BBC). Web path (no PitchAPI): **no player ratings** — analyst must label best/worst "Scout's pick".
Watched: Real Madrid (RMA, favourite, won). Deportivo is unwatched. No banter flag (queue: banter false, favourite_lost false).

## Score and events
- Goals: K. Mbappé 20' (pen, after David Mella handball), K. Mbappé 65' (Güler through ball, after Soriano's misplaced pass), J. Bellingham 78' (assist Mbappé).
- Cards: Mbappé and Marc Casadó booked 87'; Miguel Loureiro booked 84' for pulling back Bellingham (BBC live); Deportivo 3 yellows, Real Madrid 2 (BBC stats).
- Subs RMA: Camavinga off 45' (B. Silva on, ESPN), Güler off 81/83' for Vinícius, 88-89' Bellingham -> Alexander-Arnold, Mbappé -> Endrick, Diomande -> Dumfries. Subs DEP: Mella 63', Soriano+Amatucci 70', Aubameyang+Villares 76'.
- Formations: DEP 4-4-2 (Antonio Hidalgo), RMA 4-2-3-1 (José Mourinho). No shape change reported.

## Files (all under data/research/ unless stated)
| Content | File | Notes |
|---|---|---|
| BBC match page (live text, report, lineups, Opta stats, table, h2h) https://www.bbc.com/sport/football/live/crx2035y84l2t | scrape_87298a876d11.json | possession 44.4/55.6, shots 14-14, on target 7-6, box touches 21-37, saves 3-7, fouls 17-10, corners 4-6, passes 472-608, tackles 15-12, yellows 3-2; report text incl. "Mbappe has now scored against all 25 opponents he has faced in La Liga" (image caption), 17 La Liga goals, 25 in 24 games all comps; La Liga table (BAR 51 pts 18 played, RMA 43, DEP 13th 19 pts) |
| ESPN team stats https://www.espn.com/soccer/team-stats/_/gameId/401882763 | scrape_6d7847ac3407.json | big chances created DEP 0 / RMA 4, big chances missed 0 / 3, through balls 0 / 4, attempts outside box, last-five results (cached by web_data fetch; www.espn.com is proxy-blocked now) |
| ESPN match page (lineups, subs, match leaders, PA blurb) https://www.espn.co.uk/football/match/_/gameId/401882763/real-madrid-deportivo | scrape_f14e17780157.json | Match Leaders: Mbappé 6 shots, 4 SOG, 1.63 xG; Nsongo 4 shots 2 SOG 0.29 xG; Courtois 7 saves, 7 SOGA, 1.22 xGC; Román 3 saves, 6 SOGA, 3.12 xGC; PA blurb "Mbappé celebrated his 28th birthday with two goals and an assist" |
| Shot map, 28 shots with xG/xGOT/situation | data/matches/real-madrid-deportivo-2026-12-20/shots_espn.json ; derived by analysis.py -> derived.json | |
| Pre-match: Mourinho quote (official club site) | scrape_e2ed27e77dbe.json (https://www.realmadrid.com/en-US/news/football/first-team/fixtures/deportivo-real-madrid-a-por-la-victoria-en-el-ultimo-partido-del-ano-20-12-2026) | "We are playing an extremely important match, and it is crucial to win it," said Mourinho in the pre-match press conference |
| Pre-match context (BBC, 20 Dec 07:45) https://www.bbc.co.uk/sport/football/articles/crq5v57611yzo | scrape_49c41bfa2e69.json (truncated by the scraper) | Madrid "11 points behind Barcelona, albeit with a game in hand against Deportivo"; 18.35 shots/game in La Liga |
| Form | data/form/86.json (RMA), data/form/90.json (DEP) | RMA last 6 all comps WWWWDW (newest first), unbeaten; DEP LWDWWL |

## Not available
Player ratings, momentum, lineups with minutes beyond subs, xG for the shot map beyond ESPN's per-shot values, any post-match Mourinho quote (searched; none found).
