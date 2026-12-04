# Bayern Munich 1-0 SC Paderborn 07, German Bundesliga, 2026-12-04, Allianz Arena (München)
Goal: Michael Olise 11' (ESPN header "Michael Olise - 11'"). Bayern home (ESPN match page lists Bayern first, BBC "home team, Bayern Munich"); the ESPN URL slug `sc-paderborn-07-bayern-munich` is just ESPN's naming.
Favourite (Bayern) beat an unwatched club: banter false, banter_by_favourite false, favourite_lost false (data/queue.json).
Web path (no PitchAPI, ESPN id 401884718). NO player ratings on this path: label best/worst as "Scout's pick". ESPN/PA report names Ulreich man of the match (can be credited to ESPN).

Formations: Bayern 4-2-3-1 (manager Vincent Kompany), Paderborn 3-4-2-1 (manager Ralf Kettemann) - BBC lineups and ESPN "Formations & Lineups". No in-game shape change stated in any source.
Bayern XI (BBC starting lineup): Ulreich (GK); Boey, Tah, Kim Min-jae, Stanišić; Pavlović, Bischof; Olise, Karl, Brown; Codjo-Evora.
Bayern subs (ESPN match page + commentary): L. Díaz for L. Karl 59'; H. Ito for N. Brown 85'; B. Sapoko Ndiaye for M. Olise 90'+2'. Unused: Assomo, Binder, Bärtl, Maycon Cardozo, Podar-Știube, David Santos Daiber.
Paderborn XI (BBC): Noll (GK); Hansen, Götze, Scheller; Lippmann, Baack, Castañeda, Curda; Marino, Müller; Zeitler.
Paderborn subs (ESPN match page): Tigges for Marino 59'; L. Ulrich for R. Müller 59'; O. Batista Meier for Zeitler 69'; N. Mohr for Baack 78'; R. Philippe for Lippmann 78'.
Cards (ESPN commentary, 78'+ only): Olise yellow 85'; Stanišić yellow 90'+3'. Earlier cards unknown (commentary not cached before 78'; BBC page was cached pre-match).
Referee Christian Dingert (BBC Match Officials).

## Cached files (data/research/) and what is in them
- scrape_e50baa9e5bec.json = ESPN match page https://www.espn.co.uk/football/match/_/gameId/401884718/sc-paderborn-07-bayern-munich (fetched 2026-12-04T23:48:44Z, free local): FT 1-0, records after the match (Bayern 7-5-0 26 pts; Paderborn 3-4-5 13 pts), goal Olise 11', formations/lineups/subs with minutes, Match Leaders (Karl 5 shots 1 SOG 0.80 xG; O. Meier 3 shots 1 SOG 0.10 xG; Bischof 123/130 accurate passes, 12 def. interventions, 3 TKL, 7 duels won; Scheller 68/72 passes, 19 def. interventions, 5 TKL, 9 duels won; Ulreich 6 saves, 6 SOGA, 2.57 xGC; Noll 7 saves, 8 SOGA, 2.58 xGC), 41-shot map (metres), short Team Stats (xG 2.58 v 2.57; possession 59% v 41%; shots on goal 8 (35%) v 6 (33%); big chances created 5 v 3; corners 7 v 4; accurate passes 661 (90%) v 422 (85%); duels won 41 v 45; saves 6 v 7; fouls 6 v 7), H2H last 5 (Bayern won all 5: 3-2, 3-2, 6-0, 6-0, 4-0), Bundesliga table after the match (Bayern 1st 26 pts from 12; Dortmund 2nd 24 from 11; Paderborn 11th 13 from 12), news teasers.
- scrape_6f04ef609f75.json = ESPN team stats https://www.espn.com/soccer/team-stats/_/gameId/401884718 (fetched 2026-12-04T23:49:24Z, Firecrawl 1 credit): Shots (on goal 8 v 6, shots 23 v 18, blocked 7 v 3, woodwork 0 v 1, inside box 15 v 13, outside box 8 v 5), Attack (big chances created 5 v 3, big chances missed 5 v 4, through balls 3 v 2, touches in opp box 31 v 32, fouled in final third 2 v 3, corners 7 v 4), Passes (accurate 661 (90%) v 422 (85%), passes 731 v 494, back zone 278 v 253, forward zone 461 v 262, accurate long balls 30 v 26, accurate crosses 1 v 6, throws 17 v 18), Bayern last-5 table (W 6-1 Hertha cup, D 0-0 @HSV, L 2-1 @Lille UCL, D 1-1 Köln, W 2-1 @Mainz). Same 41-shot map in yards.
- scrape_e328dd2b5520.json = BBC live page https://www.bbc.com/sport/football/live/cm4gnpwp8280t (fetched 2026-12-04T23:49:30Z, Firecrawl): cached BEFORE the stats were filled. Usable: lineups, formations, managers, officials, pre-match table (last updated 2 Dec; Bayern 2nd 23 pts, Paderborn 11th 13 pts), season-so-far comparison before this match, form guide. Its Opta "Match Stats" are all 0 = NOT data, do not use.
- scrape_03e54b99a3ec.json = ESPN story (PA/AP) https://www.espn.co.uk/football/story/_/id/50687523/ulreich-heroics-send-depleted-bayern-top-bundesliga (free local): third-choice GK Ulreich (38) man of the match, six saves; Bayern top, two points clear of Dortmund before the weekend; Bayern "without 10 senior players -- including Manuel Neuer and Harry Kane"; Urbig out (head bruising in German Cup win v Hertha); Paderborn promoted, "unlucky not to take their first-ever point off Bayern"; Bayern "had scored at least five goals in each of their previous six home games"; Baack hit the crossbar "from 25 yards"; Ulreich "three crucial saves in the final 10 minutes"; quotes from Kompany and Tah ("I don't know how many goals he prevented today... Without him, it would have been different.").
- scrape_41a350aaa051.json = ESPN commentary https://www.espn.co.uk/football/commentary/_/gameId/401884718 (free local): play-by-play from 78' to full time only (saves on Meier 79', Tigges 80' header, Philippe 82' and 84'; Olise yellow 85'; Stanišić yellow 90'+3'; 2 minutes added time announced at 90').
- scrape_1627ccb3eaea.json = ESPN report URL https://www.espn.co.uk/football/report/_/gameId/401884718 - returned only news teasers (no report body). Use the story above instead.
- search_813ffdd8238c.json = Firecrawl search "Bayern Munich v SC Paderborn 07 BBC Sport" (2 credits), found the BBC live page.
- shots_espn.json (local): 41 shots parsed (Bayern 23, Paderborn 18 = team stats). ESPN labels Bayern 'MUN'; MUN = Bayern, SCP = Paderborn.
- _web_sources.json (local): ESPN match, ESPN team stats, BBC match URLs.

## Gate
Score: yes (1-0, ESPN match page + commentary + ESPN story). Team stats: yes (ESPN). Shots: yes (41, with xG/xGOT). Lineups: yes (BBC + ESPN). PASS.

## Caveats the analyst should respect
- **shots_espn.json `outcome` labels are misaligned for many shots** (e.g. shot 2 Stanišić 7' is labelled "Goal" with xGOT 0.00, while Olise 11' with xGOT 0.85 is the goal; Philippe 82' labelled "Off Target" but commentary says saved). Derive on-target from xGOT > 0 (gives 8 v 6 = ESPN shots on goal) and the scorer from the header; trust commentary for 78'+ outcomes. xG, xGOT, minute and player per shot are consistent with the cached page.
- xG: team-stats header 2.58 v 2.57; shot-map sums 2.57 v 2.63. Close but not identical: quote the header figure (2.58 v 2.57) and use shot-map sums only for halves/splits, labelled as shot-map sums.
- Baack's crossbar: ESPN story says "from 25 yards", shot map has Baack 13' at 35 yds / 32 m. Sources disagree: no distance on screen.
- Ulreich: ESPN Match Leaders 6 saves; story "six saves" (agree). "2.57 xGC" is xG conceded, not xGOT.
- No player ratings. ESPN player-stats page not cached. Possession only for the full match. Commentary only from 78'.
- Injuries (Neuer, Kane, Urbig etc.) are context only; never mock them (config/teams.json red lines).
