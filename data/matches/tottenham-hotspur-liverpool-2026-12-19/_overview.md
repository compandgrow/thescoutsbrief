# Liverpool 2-1 Tottenham Hotspur: data map (web path, no PitchAPI)
Premier League, Sat 19 Dec 2026, Anfield. espn_id 401879200. Slug tottenham-hotspur-liverpool-2026-12-19.
Goals: Gakpo 37' (LIV), Maddison 55' (TOT), Gakpo 83' (LIV). No red cards listed. Managers: Iraola (LIV), De Zerbi (TOT). Referee Chris Kavanagh.
Both sides 4-2-3-1 (BBC and ESPN lineups). Table after match (BBC): LIV 3rd 29 pts, TOT 12th 20 pts.
**No official player ratings. BBC has fan-vote "Average rating" (BBC Sport users): label best/worst "Scout's pick" and cite it as BBC reader rating.**

All files are cached under data/research/ (key = URL, markdown in ["data"]["markdown"]):
| Source | URL | Cache file | What it holds |
|---|---|---|---|
| BBC match page | https://www.bbc.com/sport/football/live/c6174j4jk17xt | scrape_73d6279b8e3a.json | report text (Gakpo brace, Spurs 12th, Anfield stat, Isak 6th match without a goal, Gakpo involved in 8 goals in 7 apps v Spurs at Anfield), BBC reader player ratings (Gakpo 7.95 best, Solanke 3.57 worst), formations, Opta match stats (possession 47/53, xG 1.6703/1.4732, shots 21/18, on target 7/7, box touches 34/37, saves 6/5, aerial duels won 4/20, passes 431/479, pass acc 83.5/87.7, tackles 11/16, cards 4/3), league table, head-to-head form guide, live text (only the last ~20 events, from 86'+) |
| ESPN match page | https://www.espn.co.uk/football/match/_/gameId/401879200/tottenham-hotspur-liverpool | scrape_3e044efc952b.json | score, goals + minutes, lineups, subs with minutes (LIV: Isak 77', Szoboszlai 78', Barcola 88', Gakpo 88', Wirtz 90+6; TOT: Tel 71', Robertson 71', Porro 89', Solanke 89'), match leaders (Gakpo 6 shots; Kudus 4), Alisson 6 saves v 7 SOG, Kinsky 5 saves, PA report |
| ESPN team stats | https://www.espn.com/soccer/team-stats/_/gameId/401879200 | scrape_28c309cf27e5.json | big chances created 3 v 2, big chances missed 1 v 1, touches in box 34 v 37, shots blocked 6 v 5, hit woodwork 1 v 0, inside box attempts 14 v 11, last five LIV results |
| ESPN shot map (parsed) | same match page | data/matches/<slug>/shots_espn.json | 39 shots: n, outcome, player, team, minute, xg, xgot, situation. shots[].xg sums to LIV 1.67, TOT 1.48 |
| Form | https://www.espn.co.uk/football/team/results/_/id/364 and /id/367 | data/form/364.json, data/form/367.json (scrapes 3c7c8913a6cf, 67338b016d87) | LIV last six WWDLLW (newest first), TOT LLDDWW, no gaps |
| Derived | analysis.py -> derived.json | here | per-half shots/xG, per-player shots, Solanke's three shots |

Search result for the BBC page: data/research/search_3aa44a959489.json.
Not available: lineup minutes for cards (BBC live text cut at 86'+), PitchAPI player stats, momentum data beyond BBC's per-minute "team with most threat" table.
