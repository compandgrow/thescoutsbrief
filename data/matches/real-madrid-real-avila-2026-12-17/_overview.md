# Real Ávila 1-3 Real Madrid, Copa del Rey (Round of 32), 2026-12-17 (ESPN 401938083)
Web path (no PitchAPI, no official player ratings): analyst must label best/worst as "Scout's pick". Favourite Real Madrid (RMA) played and won away at Municipal Adolfo Suárez, Ávila (ESPN Game Information). Real Ávila are a 4th-tier side (BBC report). No banter, no rival loss (queue.json: make_reel true, why "a favourite played").

## Facts and where they live (all under data/research/, JSON with .data.markdown)
- scrape_c5abd55066bf.json = ESPN UK match page https://www.espn.co.uk/football/match/_/gameId/401938083/real-madrid-real-avila (fetched 23:51:21Z): score header and scorers, ESPN formations (AVI 3-4-3, RMA 4-2-3-1), substitutions with minutes, bench, Match Leaders (shots/xG, passes, defensive interventions, saves), PA recap blurb, full 42-entry shot map (xG, xGOT, distance in m, situation, foot).
- scrape_adbf0da2c7cc.json = ESPN team stats https://www.espn.com/soccer/team-stats/_/gameId/401938083 (fetched 23:52:20Z): same shot map (distance in yards) plus Team Stats table: xG 2.21 v 3.44, possession 31% v 69%, shots on goal 6 v 9, big chances created 1 v 6, corners 4 v 11, accurate passes 232 (83%) v 571 (92%), duels won 37 v 40, saves 6 v 6, fouls 11 v 6 (AVI v RMA).
- scrape_9946c0fb8b8e.json = BBC Sport match page https://www.bbc.com/sport/football/live/cqr7gkkr9j8jt (fetched 23:52:21Z): report by Alex Brotherton, formations and managers (Manel 3-4-3; José Mourinho 4-2-3-1), officials (referee Manuel Jesús Orellana Cid), Opta Match Stats, season-so-far, form guide, Live Text page 1 (90'+4 back to ~80' only), and fan ratings.
- data/matches/real-madrid-real-avila-2026-12-17/shots_espn.json = parsed 42-entry shot map (.shots[]: n, outcome, player, team, pos, minute, xg, xgot, situation). _web_sources.json = source URLs.

## Score and events
Final 1-3 (ESPN, BBC agree). Goals: Dumfries 5' (RMA, assisted by Brahim Díaz per BBC report; shot xG 0.32), Carlos Espí 63' (RMA, volley from Endrick cross per BBC report), Vinícius Júnior 74' (RMA, near post per BBC), Andriy Lunin own goal 90'+1' (credited to Ávila, ESPN header "OG").
90'+1 sequence (BBC Live Text): penalty to Ávila after Militão foul on Darius Fustos, Fustos hits the bar (penalty missed, score still 0-3 per live text), then Lunin own goal makes it 1-3. ESPN shot map: Fustos 90'+1' outcome "Off Target" (xG 0.79), Lunin entry n=40 outcome "Goal".
Early chance: Antonio Molina shot saved by Lunin 1' (BBC "58 seconds"; ESPN shot 1, xG 0.35).
Subs RMA (ESPN, in for out): Rüdiger for Tchouaméni 45', Bernardo Silva for Pitarch 64', Carvajal for Vinícius Júnior 77', Mendy for Carreras 77', O. Naasei (ESPN "Oppong") for Dumfries 86' (BBC live text confirms Naasei for Dumfries 86').
Subs AVI (ESPN, in for out): Castrillejo Manso for Molina 55', Forcén for Sarr 69', Fustos for Ndiaye 69', Aniekan for González 78', Luengo for de Frutos 79'.
(ESPN scrape lists each pair as "#in, #out, minute"; inferred from starters in the lineup block. Rüdiger/Tchouaméni etc. consistent with that.)

## Opta team stats (BBC, AVI v RMA)
Possession 31.2/68.8; shots 15/26; on target 6/9; off target 4/9; outside box 5/9; woodwork 1/1; one-on-ones 0/1; offsides 1/2; touches in opp box 18/46; saves 6/6; aerials 2/5; fouls 11/6; corners 4/11; passes 279/623; pass accuracy 83.2/91.7; backward passes 42/93; forward passes 84/174; long balls 43/39; final-third passes 30/158; crosses 12/24; tackles 21/13; tackle win % 81/53.8; yellow cards 2/0; clearances 38/10.

## Match Leaders (ESPN)
Shots: M. Ndiaye Sarr 3 (1 SOG, 0.36 xG); Endrick 5 (2 SOG, 0.26 xG). Passes: De La Peña 35; Alexander-Arnold 87 (90 attempted, 1 BCC). Def. interventions: B. Diallo 19 (4 tackles, 6 duels won); Militão 9. Saves: Cortés 6 (9 SOGA, 3.44 xGC); Lunin 6 (7 SOGA, 2.22 xGC).

## Caveats for the analyst
- No official ratings. BBC page carries FAN average ratings (user votes: Vinícius 8.40 player of the match, Díaz 8.00, Alexander-Arnold 7.77, Endrick 7.50; Ávila best de la Peña 7.00, worst Molina 4.00). These are fan votes, not Opta/PitchAPI ratings: if quoted, say "BBC fans", otherwise use "Scout's pick".
- Conflict: BBC report says Fustos "scored an injury-time penalty"; BBC Live Text and ESPN shot map say the penalty hit the bar and the goal was a Lunin own goal. Use the Live Text version, or say "Ávila's consolation came in injury time" without crediting Fustos.
- Shot-map sums differ from team stats: map AVI 15 shots 2.25 xG vs team 2.21; RMA map 27 entries (includes the Lunin OG entry, so 26 shots) 3.74 xG vs team 3.44. Quote team-stat xG (2.21 v 3.44) as headline.
- ESPN header lists only Dumfries 5', Espí 63', Vinícius 74', Lunin OG 90'+1'.
- Slug folder is real-madrid-real-avila-2026-12-17 (queue.json slug is real-madrid-real-avila).
- ESPN logo alt text may mislabel; ignore.

## Not available (gaps)
- Yellow-card recipients and minutes (BBC gives only totals 2 Ávila, 0 Madrid; BBC lineup blocks came back empty of starters/subs/cards and Live Text only covers ~80'-90'+4).
- Full starting XI names from BBC (only formation positions by surname); ESPN pitch block gives surnames too.
- Live Text before ~80' (page 1 only), so no assist/goal-type detail beyond the BBC report prose.
- PitchAPI, official ratings, per-player passing/duels beyond ESPN Match Leaders.

## Analyst and trend-scout notes (added after insights.json / trends.json)
- Fustos penalty conflict: BBC report says Fustos "scored an injury-time penalty"; BBC Live Text (90'+1) and the ESPN shot map (n=39 Off Target, 0.79 xG; n=40 Lunin own goal) say he hit the bar and the goal was a Lunin own goal. insights.json/trends.json follow Live Text + ESPN; do not credit Fustos with a goal.
- xG: headline uses ESPN team-stat xG (2.21 v 3.44). Shot-map sums (AVI 2.25, RMA 3.45 excl. own goal) are used only for half splits and player xG (analysis.py, derived.json).
- Best/worst are Scout's pick (no official ratings): Vinícius Júnior / Antonio Molina; BBC ratings are fan averages.
- Reddit: `reddit.py match` and `reddit.py club RMA` returned 404, so fan_buzz is empty; reel_angle falls back to the form talking point (t1).
- Gaps: Ávila form file has ESPN result gaps, so no Ávila run is claimed. Madrid's "7 wins 1 draw in last 8 away games" is pre-match (official site). realmadrid.com scrape needed Firecrawl (local fetch 403). Firecrawl credits this task: 5 (289 to 294).
- Single-source items kept out of talking points: Mourinho's nine changes (BBC only), Vinícius "four goals in six" (PA via ESPN only).
