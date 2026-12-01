# Bayern Munich 6-1 Hertha Berlin, German Cup (DFB-Pokal) round of 16, 2026-12-01, Allianz Arena (Munich)
Bayern HOME, Hertha away (ESPN header + "Game Information: Allianz Arena"; BBC "home team, Bayern Munich"). The data/queue.json slug "hertha-berlin-bayern-munich" is ESPN's URL slug only; the folder is hertha-berlin-bayern-munich-2026-12-01.
Goals (ESPN header + key events): Olise 2', Kimmich 12', Pavlovic 22', Sessa (Hertha) 45', Upamecano 67', Pavlovic 82', Pavlovic 90'+1'. HT 3-1.
Queue flags: favourite (Bayern) won v an unwatched club: banter false, banter_by_favourite false, favourite_lost false. Per config/teams.json banter.tone.applies_to, Hertha (opponent of a favourite) may still get number-backed jabs.
Web path (no PitchAPI, ESPN id 401932935). NO player ratings: best/worst = "Scout's pick". NO shot map / xG: ESPN match page says "Data is currently unavailable" where the shot map sits; shots_espn.json is empty.

Formations (BBC + ESPN): both 4-2-3-1. Managers: Vincent Kompany (Bayern), Stefan Leitl (Hertha). Referee Sascha Stegemann.
Bayern XI (BBC): Urbig; Stanišić, Upamecano, Tah, Ito; Kimmich (c), Pavlović; Olise, Brown, Díaz; Codjo-Evora.
Bayern subs: Bischof for Codjo-Evora 60', Karl for Díaz 60', Ulreich for Urbig 60' (BBC report: Urbig "suffering a blow to the head"), Boey for Stanišić 79', Binder for Upamecano 85' (BBC live text: "because of an injury").
Hertha XI (BBC): Gersbeck; Zeefuik, Gechter, Kolbe, Pedersen; Sessa, Seguin; Adewumi, Thorsteinsson, Brekalo (c); Grønning.
Hertha subs: Alfa-Ruprecht for Thorsteinsson and Nilsson for Grønning at half-time (BBC 46', ESPN 45'); Eitschberger for Pedersen 72', Telib for Seguin 72', Gouram for Adewumi 80'.
Cards: Codjo-Evora (BAY) yellow 8'; Nilsson (BSC) yellow 56'.

## Cached files (data/research/) and what is in them
- scrape_ec1529c5bea4.json = ESPN match page https://www.espn.co.uk/football/match/_/gameId/401932935/hertha-berlin-bayern-munich : FT 6-1, scorers/minutes, formations, lineups, subs, Match Leaders (Olise 6 shots 5 SOG 1 G; Brekalo 4 shots 2 SOG; Kimmich 67 acc. passes of 72, 6 def. interventions; Gechter 66 of 73, 4 def. int.; Urbig 3 saves 4 SOGA 1 GA; Gersbeck 14 saves 20 SOGA 6 GA), short Team Stats (possession 58% v 42%; shots on goal 20 (61%) v 5 (42%); shots 33 v 12; acc. passes 540 (90%) v 353 (84%); passes 599 v 421; corners 5 v 3; offsides 2 v 1; tackles 9 v 9; clearances 24 v 12; blocked 8 v 3; saves 4 v 14; fouls 5 v 11), H2H last 5, venue, ESPN/PA recap teaser. No shot map.
- scrape_f6645ee9427d.json = ESPN team stats https://www.espn.com/soccer/team-stats/_/gameId/401932935 : Shots (20 on goal v 5, 33 v 12, blocked 8 v 3), Passes (540 (90%) v 353 (84%), 599 v 421, throws 8 v 10), Bayern last 5 (D 0-0 HSV, L 1-2 Lille, D 1-1 Köln, W 2-1 Mainz, W 2-0 Atlético).
- scrape_e584b85c4f89.json = ESPN UK team stats https://www.espn.co.uk/football/team-stats/_/gameId/401932935 : same team-stat block as the match page.
- scrape_2e02c448a482.json = ESPN player stats https://www.espn.co.uk/football/player-stats/_/gameId/401932935 : per player G, A, SOG, SHOT, AC.PASS, PASS, TKL, CLR, DINT, FC; GK GA/SV/SOGA. Rows follow the name order within each position group (see analysis.py for the parsed table).
- scrape_2f92c4564203.json = BBC Sport live page https://www.bbc.com/sport/football/live/ckpqrv52v8xyt (Firecrawl, JS): report text (Pavlovic hat-trick; "scored more goals against Hertha Berlin than he had managed all season" (photo caption); holders; Urbig off at 60' after a blow to the head; Bayern without Kane, Musiala, Neuer, Laimer, Gnabry; won the cup "for a record 21st time last season"; QF in February), lineups/formations/managers/cards/subs, officials, Opta Match Stats (possession 58.3% v 41.7%; shots 33 v 12; on target 20 v 5; off target 5 v 4; attempts out of box 11 v 4; one-on-one attempts 3 v 0; box touches 43 v 22; GK saves 4 v 14; aerial duels won 10 v 2; fouls 5 v 11; corners 5 v 3; offsides 2 v 1; passes 599 v 421; pass accuracy 90.2 v 83.8; backward 111 v 72; forward 178 v 152; long balls 51 v 59; successful final-third passes 142 v 57; crosses 7 v 12; tackles 14 v 19; won tackle % 64.3 v 47.4; yellows 1 v 1; clearances 24 v 12), DFB-Pokal season so far (Bayern 16 scored 3 conceded; Hertha 4 scored 7 conceded), form guide all comps (Hertha last five W: Karlsruher SC 4-0, Energie Cottbus, Wolfsburg, Kaiserslautern (2. Bundesliga), Jeddeloh (DFB Pokal)), previous meetings, Live Text (last 20 entries only, ~85'+ incl. goals 5 and 6 with assists).
- scrape_be87bdf7f0fe.json = ESPN/PA report https://www.espn.co.uk/football/report/_/gameId/401932935 (free local): ended a three-game winless run; three goals in 22 minutes; Olise scored 2 minutes into his return from injury; Kimmich scored direct from a corner and is about to start a three-match ban; Kimmich assisted Pavlovic 22'; Díaz shot just wide; Upamecano lost possession for Sessa's goal (Grønning assist); Upamecano's 67' goal deflected Bischof's shot; Pavlovic 82' top corner from Olise's pass; 90'+1' completed a team move.
- scrape_5fbf8eb63147.json = ESPN commentary https://www.espn.co.uk/football/commentary/_/gameId/401932935 (free local): Key Events only (goals, subs, cards with minutes); no full play-by-play.
- search_0ea6baa39203.json = Firecrawl search used to find the BBC page.
- shots_espn.json (local): EMPTY (no shot map on ESPN for this match).
- _web_sources.json (local): source URLs; note the auto-found BBC URL (cklyl9ndz8zpt) is the WRONG match (Kaiserslautern v Freiburg); the correct one is ckpqrv52v8xyt.
- ESPN labels Bayern "MUN" (its abbreviation) and BBC "FCB"; Hertha is "BSC" on both.

## Gate
Score: yes (ESPN + BBC). Team stats: yes (ESPN + BBC Opta). Shots: no shot map (team shot totals only). Lineups: yes (BBC + ESPN). PASS (score + team stats + lineups).

## Caveats the analyst should respect
- No xG, no shot map, no half-split stats. Only goal minutes (and subs) give a half-by-half view.
- No player ratings: best/worst = Scout's pick from ESPN player stats.
- ESPN recap dateline/weekday text says "Wednesday"; the match was Tuesday 1 Dec (BBC fixtures list "Tuesday 1st December"). Don't use the weekday.
- Urbig (head knock) and Upamecano (injury sub 85') injuries are context only, never mocked.
- Kimmich's upcoming ban relates to the hair-pull red card at Hamburg (factual, on-pitch).
