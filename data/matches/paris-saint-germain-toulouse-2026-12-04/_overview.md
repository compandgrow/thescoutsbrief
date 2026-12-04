# Toulouse 0-2 Paris Saint-Germain, French Ligue 1, 2026-12-04, Stadium Municipal de Toulouse
ESPN id 401876378. PSG were AWAY (ESPN Game Information "Stadium Municipal de Toulouse"; ESPN lists Toulouse first).
Goals (ESPN shot map, both marked "Goal"): Mark McKenzie 15' own goal (TOU, shot #7, xGOT 0.95, no xG); Ferran Torres 30' (PSG, shot #10, xG 0.21, xGOT 0.88, Regular Play, 9 m).
Assist (ESPN player stats): Nuno Mendes A 1 (the only PSG player with an assist), so Mendes set up Torres 30'.
RED CARD: the ESPN header (match, report, commentary and player-stats pages) also lists "Senny Mayulu - 64'". It is not a goal (score 2, no 64' shot, Mayulu G 0): the official PSG report (psg.fr, data/research/scrape_1b1a37a15a42.json, found by trend-scout) says "l'expulsion de Senny Mayulu (64e)". PSG played with 10 men from 64'. Reason not stated.
Favourite (PSG) played and won away: banter false, banter_by_favourite false, favourite_lost false (data/queue.json).
Web path (no PITCHAPI_API_KEY). NO player ratings on this path: label best/worst as "Scout's pick".
Formations (ESPN): Toulouse 4-4-2, PSG 4-2-3-1. Managers: not in any cached post-match page (BBC search snippet names Toulouse boss Jens Berthel Askou, data/research/search_95d9aae703aa.json).
Referee/officials: not available.
Toulouse XI (ESPN): Restes; Diallo, McKenzie, Koumbassa, Tapé; Sigur, Cásseres Jr., Jørgensen, Oppong; Russell-Rowe, Tengstedt.
Toulouse subs (ESPN + commentary): Azizi for Oppong 78'; Dønnum for Diallo 78' (injury, commentary); Hidalgo for Russell-Rowe 78'.
PSG XI (ESPN): Safonov; Zaïre-Emery, Marquinhos, Zabarnyi, N. Mendes; Neves, Vitinha; Dembélé, Mayulu, Godts; F. Torres.
PSG subs (ESPN + commentary): Akliouche for Dembélé 59'; Beraldo for Vitinha 73'; L. Hernández for N. Mendes 73'; Dro Fernández for F. Torres 81'; Pacho for Marquinhos 81'.
Cards: Mayulu 64' red (PSG, psg.fr); Diallo 70' yellow (TOU, "bad foul", ESPN commentary); Beraldo 90' yellow (PSG, ESPN commentary).
Added time: 4 minutes (commentary 90').

## Cached files (data/research/) and what is in them
- scrape_072b6c397fbe.json = ESPN match page https://www.espn.co.uk/football/match/_/gameId/401876378/paris-saint-germain-toulouse (fetched 2026-12-04T23:48:45Z, free local fetch): score, goal list (see conflict), records after match (TOU 4-5-4 17 pts, PSG 10-2-1 32 pts), formations/lineups/subs, Match Leaders (Tapé 2 shots 1 SOG 0.08 xG; Mayulu 4 shots 1 SOG 0.41 xG; Cásseres Jr. 59 acc passes of 71, 1 BCC; Vitinha 81 acc passes of 85; Koumbassa 10 def. interventions; Zaïre-Emery 16 def. interventions, 1 TKL, 4 DUELW; Restes 4 saves, 6 SOGA, 1.41 xGC; Safonov 2 saves, 2 SOGA, 0.72 xGC), 27-entry shot map (incl. the own goal), Team Stats section (xG 0.72 v 1.41, possession 43% v 57%, shots on goal 2 (25%) v 5 (28%), big chances created 2 v 2, corners 5 v 8, accurate passes 384 (83%) v 569 (89%), duels won 43 v 40, saves 4 v 2, fouls 12 v 8), head-to-head last 5, Ligue 1 table after match (PSG 1st 13 GP 32 pts +17; Paris FC 2nd 12 GP 23; Toulouse 10th 13 GP 17).
- scrape_9c2a311beeb4.json = ESPN team stats https://www.espn.com/soccer/team-stats/_/gameId/401876378 (fetched 2026-12-04T23:49:18Z, Firecrawl 1 credit): Shots (on goal 2 v 5, shots 8 v 18, blocked 3 v 5, woodwork 0 v 0, inside box 5 v 10, outside 3 v 8), Attack (big chances created 2 v 2, big chances missed 2 v 1, through balls 0 v 3, touches in opp box 29 v 31, fouled in final third 1 v 3, corners 5 v 8), Passes (accurate 384 (83%) v 569 (89%), passes 463 v 639, back zone 206 v 271, forward zone 276 v 379, accurate long balls 20 v 22, accurate crosses 4 v 2, throws 20 v 15), Toulouse last 5 before this game (W Rennes 3-2, D Lens 1-1, W Strasbourg 3-1, L Marseille 0-2, D Troyes 0-0).
- scrape_f92e2107ddb5.json = ESPN player stats https://www.espn.co.uk/football/player-stats/_/gameId/401876378 (free local fetch): per player TCH/G/A/xG/xA/SOG/SHOT/BCC/DINT/DUELW; keepers GA/SV/SOGA/xGC/xGOTC/GP/BCS. Rows follow the name order within each position group. Key rows: PSG Torres 28 TCH, 1 G, 0.21 xG, 1 SOG, 1 shot, 1 BCC, 0.49 xA; Neves 106 TCH, 3 shots, 12 DINT, 9 DUELW; Vitinha 99 TCH, 2 SOG; Zaïre-Emery 95 TCH, 16 DINT; Mayulu 50 TCH, 0 G, 0.41 xG, 4 shots; Dembélé 63 TCH, 0.18 xG, 4 shots, 0 SOG; Godts 82 TCH, 7 DUELW; N. Mendes 87 TCH, 1 A, 0.32 xA, 1 BCC; Zabarnyi 11 DINT; Akliouche 0.31 xG; Safonov 2 SV, 0.72 xGC, 0.43 xGOTC, GP +0.43, 1 BCS. Toulouse Tengstedt 0.41 xG, 2 shots, 1 SOG; Cásseres Jr. 88 TCH, 1 BCC; Tapé 74 TCH, 1 BCC, 10 DINT; Koumbassa 10 DINT; McKenzie 10 DINT; Restes 4 SV, GA 2, xGOTC 1.46, GP -0.54.
- scrape_5f8e13fb75bc.json = ESPN commentary https://www.espn.co.uk/football/commentary/_/gameId/401876378 (free local fetch): 70' to FT only (Diallo yellow 70', Oppong header too high 72', subs, Akliouche miss 79' assisted by Torres, Torres offside 80', Azizi header blocked 84', Beraldo yellow 90', 4 added minutes, Godts shot saved 90'+4').
- scrape_4678cd0d08f6.json = ESPN report https://www.espn.co.uk/football/report/_/gameId/401876378 (free local fetch): "No Story Available" (no match report yet); same table/header.
- scrape_5dc1187d534d.json = BBC Sport page https://www.bbc.com/sport/football/live/cmkg51n1xze6t (Firecrawl, fetched twice, last 2026-12-04T23:50:11Z): still the PRE-MATCH head-to-head page, no lineups or Opta match stats. Usable pre-match facts: table "Last Updated 30th November 2026" (PSG 1st 29 pts, Toulouse 10th 17), season so far (goals 19 v 27, conceded 17 v 12, shots 117 v 181, SOT 56 v 95, pass accuracy 85.69 v 91.15, points from losing position 2 v 11), form guide all comps (PSG last 5 before: W Lorient 2-0, D Roma 2-2 UCL, W Nice 3-2, W Troyes 1-0, W Villarreal 6-0 UCL; Toulouse: W Rennes 3-2, D Lens 1-1, W Strasbourg 3-1, L Marseille 0-2, D Troyes 0-0), previous meetings (PSG 3-1 Toulouse 3 Apr 2026; Toulouse 3-6 PSG 30 Aug 2025; Toulouse 0-1 PSG 15 Feb 2025).
- search_95d9aae703aa.json = Firecrawl search "Toulouse v Paris Saint-Germain BBC Sport" (2 credits): BBC page URL + BBC article "From plastic pitch to PSG - Askou's transformational year".
- shots_espn.json (local): 26 shots (PSG 18, TOU 8; own goal excluded), xG/xGOT/minute/situation; xG sums PSG 1.43, TOU 0.71 (rounding v ESPN 1.41 / 0.72). Counts match team stats (18 v 8).
- _web_sources.json (local): the ESPN/BBC URLs.

## Gate
Score: yes. Team stats: yes (ESPN). Shots: yes (26). Lineups: yes (ESPN). PASS.

## Caveats for the analyst
- No player ratings. Best/worst = "Scout's pick".
- Mayulu 64' = red card (psg.fr), never a goal.
- No match report and no BBC Opta match stats; commentary covers 70'+ only. How the goals were made (beyond Mendes' assist) is not described.
- League run/streaks are not in this match's cached pages: leave them to trend-scout (computed form from ESPN results).
