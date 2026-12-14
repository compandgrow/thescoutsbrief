# TSG Hoffenheim 3-1 Bayern Munich, German Bundesliga, 2026-12-13, PreZero Arena (Sinsheim)
Goals (ESPN match page): Hlozek 19' (pen), Nathaniel Brown 29' (Bayern), Hlozek 65', Asllani 85'. Favourite (Bayern) LOST away to an unwatched club: banter false, banter_by_favourite false, favourite_lost true (data/queue.json, confirmed by ESPN and BBC: FT 3-1). No banter; Scout is gutted/honest.
Web path (no PitchAPI, ESPN id 401884707). NO player ratings: label best/worst as "Scout's pick".
Formations (BBC): Hoffenheim 4-4-1-1 (manager Christian Ilzer), Bayern 4-2-3-1 (manager Vincent Kompany). ESPN shows 4-4-1-1 / 4-2-3-1.
Bayern XI (BBC): Ulreich; Stanisic, Upamecano, Tah (c), Ito; Pavlovic, Bischof; Karl, Brown, Diaz; Codjo-Evora. Subs: Davies for Codjo-Evora 46' (ESPN: 45'), Boey for Stanisic 70', Gnabry for Ito 71', Binder for Karl 84'. Bayern 0 yellows.
Hoffenheim XI (BBC): Baumann (c); Coufal, Hranac, Machida, Rots; Conte, Avdullahu, Prass, Daghim; Asllani; Hlozek. Subs: Burger for Prass 46', Wimmer for Conte 64', Lemperle for Hlozek 78', Abraha for Asllani 88', Kramaric for Daghim 88'. Yellows: Avdullahu 55', Lemperle 81', Burger 90'+3 (3).
Referee Felix Zwayer (BBC). Bayern without Kane, Olise, Musiala (BBC report).

## Cached files (data/research/) and what is in them
- scrape_11d720c49491.json = ESPN match page https://www.espn.co.uk/football/match/_/gameId/401884707/bayern-munich-tsg-hoffenheim (fetched 2026-12-13T23:51:21Z): FT 3-1, records after match (Hoffenheim 5-1-7 16 pts, Bayern 7-5-1 26 pts), scorers, formations/lineups/subs with minutes, Match Leaders (Hlozek 7 shots 3 SOG 1.65 xG; Diaz 3 shots 1 SOG 0.28 xG; Avdullahu 46 accurate passes; Pavlovic 100 accurate passes of 110; Machida 12 defensive interventions, 1 tackle, 9 duels won; Stanisic 11 def. interventions; Baumann 1 save, 2 SOGA, 1.07 xGC; Ulreich 5 saves, 8 SOGA, 4.11 xGC), AP/PA match teaser ("Bayern Munich lose again to sink to third in Bundesliga"; NB BBC table puts Bayern 4th: do not quote a league position), 27-shot map, Team Stats (xG 4.11 v 1.07, possession 38% v 62%, SOG 9 v 2, big chances created 5 v 2, corners 4 v 3, accurate passes 315 (79%) v 564 (85%), duels won 37 v 40, saves 1 v 5, fouls 9 v 7), H2H.
- scrape_8234280a69ce.json = ESPN team stats https://www.espn.com/soccer/team-stats/_/gameId/401884707 (fetched 23:52:56Z): shots on goal 9 v 2, shots 19 v 8, blocked 0 v 2, woodwork 0 v 0, attempts inside box 16 v 6, outside 3 v 2, big chances created 5 v 2, big chances missed 6 v 1, through balls 1 v 2, touches in opposition box 34 v 19, corners 4 v 3, passes 401 v 663, accurate crosses 6 v 0, Hoffenheim last-5 results. Same 27-shot map in yards.
- scrape_2cf2ee6d1f80.json = BBC live page https://www.bbc.com/sport/football/live/cq7725d16e5kt (fetched 23:53:06Z): report by Adam Millington (Bayern's first Bundesliga defeat of the season, after the 5-3 Slavia Prague defeat in midweek, four points behind leaders Dortmund; Diaz fouled Coufal for the penalty; Brown one-two with Karl; Ulreich tipped Asllani's panenka over after Pavlovic fouled Hlozek; Hlozek's second after a passing move; Asllani's near-post finish; Bayern home to Werder Bremen on Friday), Bundesliga table (Dortmund 30, Leverkusen 28, Freiburg 27, Bayern 4th 26, Hoffenheim 13th 16; played 13 each), lineups, cards, officials, Opta Match Stats (possession 38.4% v 61.6%; shots 19 v 8; on target 9 v 2; box touches 34 v 19; GK saves 1 v 5; aerials won 8 v 4; fouls 9 v 7; corners 4 v 3; shots off target 10 v 4; offsides 2 v 3; passes 401 v 663; pass accuracy 78.6 v 85.1; forward passes 167 v 199; final-third passes 72 v 148; crosses 15 v 8; tackles 13 v 9; won tackle % 38.5 v 55.6; yellows 3 v 0; clearances 28 v 17), season comparison, head-to-head (Hoffenheim 1-4 Bayern 20 Sep 2025; Hoffenheim 0-4 Bayern 17 May 2025).
- scrape_b0f24859a32e.json = ESPN Bayern results page https://www.espn.co.uk/football/team/results/_/id/132 (23:51:16Z) -> data/form/132.json (LLWWDL newest first, includes this match).
- scrape_67338b016d87.json / search_1900aba075f6.json = other fetches mentioning Hoffenheim (search that found the BBC page).
- shots_espn.json (local): 27 shots parsed (Hoffenheim 19, Bayern 8; matches team stats). ESPN labels Bayern 'MUN' (its abbreviation); MUN = Bayern, TSG = Hoffenheim. Shot-map xG is per shot; sum it yourself (team-stat header: 4.11 v 1.07).
- data/form/132.json (Bayern) and data/form/7911.json (Hoffenheim, WWDLWL newest first).
- _web_sources.json (local): ESPN match, ESPN team stats, BBC match URLs.

## Gate
Score: yes (3-1, ESPN + BBC). Team stats: yes (ESPN + BBC Opta). Shots: yes (27). Lineups: yes (BBC + ESPN). PASS.

## Caveats the analyst should respect
- No player ratings. Best/worst = "Scout's pick". ESPN player-stats page not cached.
- Possession only for the full match (no half split). No commentary cached: use shot-map minutes and BBC report for events.
- ESPN shot 10 (Asllani penalty 32') is "Saved"; BBC says Ulreich "tip[ped]" it over. Say "Ulreich stopped it", never "saved it on target".
- ESPN says Bayern "third", BBC table says 4th (Freiburg 27 pts on 13 games). Avoid any league position; use points/gap ("four points behind Dortmund", BBC).
- Substitution minute: Davies on 46' (BBC lineups) vs 45' (ESPN). Say "at half-time".
- Injuries (Kane, Olise, Musiala) are context only; never mock them.
