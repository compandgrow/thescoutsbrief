# PSG 2-0 Mamelodi Sundowns (ESPN id 401931554) - data map

Web path (no PitchAPI). Every number below comes from the cached pages listed here; nothing else is a source.
Competition: FIFA Intercontinental Cup, Final. Date: 2026-12-16 (ESPN page timestamp 06:28 pm). Venue: Ahmad bin Ali Stadium, Doha/Al Rayyan, Qatar.
Home (listed first): Paris Saint-Germain. Away: Mamelodi Sundowns. Result: FT 2-0 (no extra time or penalties shown).
Managers: Luis Enrique (PSG), Miguel Cardoso (Sundowns). Referee: Ivan Barton (BBC).

## Cached sources (data/research/)
- A = scrape_ef6dbe4fdaa8.json  ESPN UK match page (https://www.espn.co.uk/football/match/_/gameId/401931554/mamelodi-sundowns-paris-saint-germain), fetched 2026-12-16T23:51:34Z
- B = scrape_b70305d66415.json  ESPN team-stats page (https://www.espn.com/soccer/team-stats/_/gameId/401931554), fetched 23:52:04Z. Thin: shots, shots on goal, blocked, passes, throws only; no possession.
- C = scrape_c7dbf3425147.json  BBC Sport match page (https://www.bbc.com/sport/football/live/crz9d77wkvyxt), fetched 23:52:16Z. Field path: data.markdown.

## Facts and where they are
- Score, scorers: A, B header. Ferran Torres 44' (BBC: tap-in from a Nuno Mendes cross), Quentin Ndjantou 87' (BBC: left-footed from a tight angle on the left, assisted by Mika Godts, fast break). C report + live text.
- Narrative (C): PSG dominated; Sundowns had no shot on target until 63' (Thabang Matuludi, straight at Safonov); PSG wasted second-half chances; PSG now hold Ligue 1, Champions League, Uefa Super Cup and this trophy; PSG also won this competition last season. ESPN AP recap line (A): "retain the Intercontinental Cup crown".
- Team stats, ESPN (A "Team Stats"): possession 67-33; shots on goal 6 (29%) - 1 (50%); shots 21-2; accurate passes 689 (92%) - 294 (78%); passes 752-375; corners 10-0; offsides 9-5; tackles 2-12; clearances 4-26; shots blocked 4-0; saves 1-4; fouls 5-8. B adds throws 26-16.
- Team stats, BBC/Opta (C "Match Stats"): possession 66.8-33.2; shots 21-2; on target 6-1; off target 11-1; shots in/out of box: attempts outside box 10-1; touches in opposition box 48-3; saves 1-4; aerial duels won 13-8; fouls 5-8; corners 10-0; offsides 9-5; total passes 750-375; pass accuracy 91.6%-78.4%; backward passes 117-81; forward 183-133; long balls 53-51; final-third passes 205-7; crosses 12-4; tackles 7-17; tackle win % 28.6-70.6; yellow cards 0-1; clearances 5-27.
- CONFLICTS between A and C: passes 752 v 750, tackles 2-12 v 7-17, clearances 4-26 v 5-27. Use one source consistently per stat and cite it; do not mix. Prefer C (Opta) for tackles/clearances/passes, A for possession rounded (67%).
- Formations: PSG 4-3-3, Sundowns 5-4-1 (C; A shows "4-3-3 / 5-4-1").
- Starting XI PSG (C pitch order): Safonov; Hakimi, Marquinhos, Pacho, Nuno Mendes; Zaire-Emery, Vitinha, Joao Neves; Dembele, Mayulu, Torres. (A lists Safonov, Marquinhos, Pacho, Mendes, Hakimi, Neves, Vitinha, Zaire-Emery, Dembele, Torres, Mayulu.)
- Starting XI Sundowns (C): Williams; Matuludi, Khoza, Mvala, Ndamane, Lunga; Tau, Aubaas, Teboho Mokoena, Morena; Allende. (A also lists Allende, Morena, Mokoena, Aubaas, Tau, Lunga, Matuludi, Ndamane, Mvala, Khoza, Williams.)
- Substitutions: A (ESPN) PSG 58' Godts/Akliouche and Torres/Dembele pairs, 67' Ruiz for Zaire-Emery, 84' Ndjantou for Mayulu (arrow direction not extractable from the markdown for the 58' pairs: verify before naming who went off). C live text confirms 84' Ndjantou replaces Mayulu; 83' Sundowns Rayners for Aubaas, Van Wyk for Arthur Sales, Modiba for Lunga. A: Sundowns Arthur on for Tau at 19', Morena for Zwane 72'. C substitutes/cards lists are empty in the markdown; only A has benches.
- Cards: C stats show Sundowns 1 yellow, PSG 0. Player and minute not in cache.
- Match leaders (A): total shots Neves 4 (0 on target), Matuludi 1 (1 SOT); accurate passes Vitinha 107 (115 passes), Mokoena 36 (40); defensive interventions Mendes 1, Mvala 8; saves Safonov 1 (1 SOGA, 0 GA), Williams 4 (6 SOGA, 2 GA).
- Live text (C, page 1 only, 79' to 90'+5): includes Ruiz, Godts, Mendes, Hakimi attempts (all PSG, saved/missed) and the 87' goal. First-half events are not in cache except the 44' goal from the report text.
- Form (B "Last five", PSG): W 2-0 Paris FC (L1, 12 Dec), D 1-1 Aston Villa (A, UCL, 8 Dec), W 2-0 Toulouse (A, 4 Dec), W 2-0 Lorient (28 Nov), D 2-2 Roma (UCL, 25 Nov). C form guide shows Sundowns: D 0-0 Palmeiras (Intercontinental Cup), W 3-0 Polokwane City (PSL), W 5-1 Kruger United (PSL), L 1-2 Kaizer Chiefs (League Cup), L 1-3 USM Alger (CAF Super Cup) (order as printed, not date-verified).
- DO NOT USE: C "Head to Head / Season so far" block (goals 2-2, shots 17-24) - it is unlabelled and does not match this game.

## Not available
- No shot map / xG / xGOT: ESPN page had no shot-map section (shots_espn.json has 0 shots). Team-level shot counts only.
- No player ratings: tell the analyst to label best/worst as "Scout's pick".
- No per-player stats beyond the match leaders above; no full events timeline; no assists list except those named in BBC text.

## Gate
- Score: PASS. Team stats: PASS (ESPN + BBC/Opta, with the conflicts above). Lineups/formations/subs: PASS (starters and formations; some sub direction ambiguous). Shots: team totals only, no per-shot xG: PARTIAL.
