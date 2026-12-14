# Crystal Palace 2-1 Manchester United, Premier League, 13 Dec 2026 (ESPN 401879207)
Venue Selhurst Park. Goals: Mateta 35', 59' (CRY); Mbeumo 81' (MUN). Formations: CRY 3-4-2-1, MUN 4-2-3-1. Favourite lost (MUN): no banter. Watched: MUN.
Standings: CRY 20th, 11 pts; MUN 19th, 11 pts (15 games).

## Cached sources (data/research/)
- `scrape_065fdee2e4ea.json` ESPN match page (https://www.espn.co.uk/football/match/_/gameId/401879207/manchester-united-crystal-palace): score, goals, lineups + subs with minutes, Match Leaders (shots, passes, defensive, saves incl. xGC), recap text.
- `scrape_cca30f874f53.json` ESPN team stats (https://www.espn.com/soccer/team-stats/_/gameId/401879207): xG 1.83/3.01, possession 36/64, shots on goal 4/8, big chances 3/3, corners 0/10, passes, duels, saves 7/2, fouls; commentary; shot map (34 shots, with xG).
- `scrape_7a65f01afa36.json` BBC match page (https://www.bbc.com/sport/football/live/cj5y1rqxl027t): live posts with manager/pundit quotes, BBC user (fan) player ratings, match report + analysis, Match Stats (shots 9/25, touches in box 17/44, tackles, clearances, xG open play, crosses 5/27), lineups, head-to-head, form.
- `scrape_738e3a391ae5.json` ESPN United results (id 360). `search_73099509ae38.json` BBC search result.
- `data/matches/<slug>/shots_espn.json`: per-shot minute, player, outcome, xG (parsed, 34 shots). Derived halves in `derived.json` via `analysis.py`.

## Notes for the analyst
- No official player ratings. BBC page has user (fan) average ratings only; label best/worst "Scout's pick".
- Official xG (ESPN/BBC): CRY 1.83, MUN 3.01. Shot-sum from shot map: CRY 1.86.
