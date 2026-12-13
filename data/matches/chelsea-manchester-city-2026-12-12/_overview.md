# Manchester City 3-3 Chelsea (Premier League, 2026-12-12, Etihad) - espn_id 401878742
Home: Manchester City (MCI, Maresca, 4-2-3-1). Away: Chelsea (CHE, Alonso, 4-2-3-1). Goals: Colwill 20' (CHE), Haaland 52', Ndiaye 62', Rogers 74' (CHE), Palmer 78' (CHE), Colwill OG 84' (MCI). 11 min added time. Not a watched-favourite match (two watched clubs, no favourite): no banter.

Cached pages (data/research/):
- scrape_353decbecf86.json = ESPN match page https://www.espn.co.uk/football/match/_/gameId/401878742/chelsea-manchester-city : lineups, subs (Ndiaye on 45', Cherki 82', Welbeck 26', Henderson 66', Estevao/Gusto 76'), Match Leaders (Haaland 6 shots 3 SOG 1.98 xG; Martinez 4 saves 7 SOGA 3.41 xGC), full-time commentary summary, shot map (23 shots, xG/xGOT, minute, situation).
- scrape_c7a37caf2452.json = ESPN team stats https://www.espn.com/soccer/team-stats/_/gameId/401878742 : shots 15 v 7, on goal 6 v 3, blocked 7 v 2, woodwork 1 v 0, inside box 13 v 4, big chances created 3 v 1, big chances missed 2 v 0, touches in opp box 34 v 9, corners 13 v 5, passes 673 v 323 (89% v 79%).
- scrape_ef5e8f9f88be.json = BBC Sport match page https://www.bbc.com/sport/football/live/cq7025dp5nj2t : live posts (manager and player quotes, VAR panel, stats posts), BBC reader PLAYER RATINGS (fan vote, not Opta), formations, lineups with sub minutes, Match Stats (possession 67.9/32.1, xG 3.27 v 1.53, shots, saves 0 v 4, fouls 14 v 9, yellow cards 2 v 4, clearances 14 v 27), Head to Head season stats, form guide, table (City 2nd 28 pts, Chelsea 7th 23 pts).
Derived: shots_espn.json (parsed shot map), analysis.py -> derived.json (halves, per-player xG). _web_sources.json lists the source URLs.

No PitchAPI player ratings. Best/worst = "Scout's pick" built from BBC reader ratings (label as BBC readers' rating). Chelsea's own goal row (Colwill 84') sits under CHE in the shot map: it is a City goal.
