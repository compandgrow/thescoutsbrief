# PSG 2-0 Paris FC — Ligue 1, 2026-12-12 (ESPN 401876370), Parc des Princes
Data mode: web path (no PitchAPI). No player ratings exist: best/worst are "Scout's pick".
Slug (as written by engine/web_data.py): paris-fc-paris-saint-germain-2026-12-12 (queue.json slug: paris-fc-paris-saint-germain).

## Complete: yes (score, team stats, shots, lineups all present)
| Fact | Where |
|---|---|
| Score, goals (Vitinha 10' pen, Ndjantou 42'), formations 4-3-3 v 4-2-3-1, subs with minutes, match leaders (shots, SOG, xG per player, saves), team stats (xG 2.70 v 1.08, possession 58/42, SOT 5/3, big chances created 2/2, corners 9/5, passes 597 v 429 accurate, duels 40/40, saves 3/3, fouls 9/9), Ligue 1 table (PSG 35 pts, Marseille 24, Paris FC 24 third), H2H, ESPN headline "PSG go 11 points clear" | ESPN match page: data/research/scrape_7f6baec9e184.json (https://www.espn.co.uk/football/match/_/gameId/401876370/paris-fc-paris-saint-germain) |
| Shots 19 v 12, SOT 5/3, blocked 5/3, woodwork 1/0, attempts inside box 14/7, big chances created 2/2 and missed 3/2, touches in opposition box 40/15, accurate passes, throws | ESPN team stats: data/research/scrape_60aacf8fe45e.json (https://www.espn.com/soccer/team-stats/_/gameId/401876370) |
| Per-shot map (31 shots, minute, player, xG, xGOT, situation, outcome) | data/matches/paris-fc-paris-saint-germain-2026-12-12/shots_espn.json (parsed from the ESPN match page) |
| BBC report (penalty retake, Trapp, Ndjantou ex-Paris FC academy, crossbar, 11 league wins in a row), Opta stats (possession 57.6/42.4, shots 19/12, box touches 40/15, tackles 16/22, clearances 20/13, yellow card Zabi 66'), lineups with managers (Luis Enrique, Liam Rosenior), subs, referee, live text from 76' only | BBC: data/research/scrape_7d41cfe7d672.json (https://www.bbc.com/sport/football/live/ck987m0zml4yt) |

## Gaps / caveats for the analyst
- No player ratings: label best/worst "Scout's pick".
- ESPN live commentary not cached (BBC live text only covers 76' onwards).
- ESPN shows Big Chances Created 2/2 but Missed 3/2 (internally odd): prefer other numbers.
- BBC prose says Paris FC are "level on points with second-placed Lyon", but BBC's own table has Marseille 2nd on 24 and Lyon 4th on 23: do not use the Lyon line.
- BBC H2H list shows PSG 2-1 Paris FC on 4 Jan 2026 (league), yet BBC prose says Paris FC won both league derbies last season: do not use that claim.
- Minute differences: ESPN 10' (penalty goal) v Reuters "eighth minute" handball; ESPN 35' v Reuters 36th for Ndjantou's crossbar shot: avoid exact minutes for those.
