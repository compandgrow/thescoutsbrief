# Arsenal 3-2 Manchester United — Premier League, Sun 20 Dec 2026 (Emirates Stadium)

ESPN id 401879204 · slug `manchester-united-arsenal-2026-12-20` · web path (no PitchAPI) · ESPN home = Arsenal (ARS), away = Man United (MAN in shot map).
Referee Jarred Gillett (BBC Team Lineups). Managers: Mikel Arteta (ARS), Mauricio Pochettino (MUN). Both 4-2-3-1 (BBC Team Lineups; ESPN Formations). No formation change recorded in either source.

Favourite check: Man United = favourite, **lost** (`favourite_lost`). Arsenal = watched rival, **won** (no banter beat; a cheeky number-backed jab is fine, nothing at United's expense beyond a self-aware dig).
Table after the match: Arsenal 1st, 37 pts (P16 W11 D4 L1, GF28 GA14); Man United 20th, 11 pts (P16 W2 D5 L9, GF21 GA35). Source: BBC "Premier League Table".

## Cached files (all paths relative to the repo root)
| File | What it holds |
|---|---|
| `data/matches/manchester-united-arsenal-2026-12-20/shots_espn.json` | 27 shots (ARS 11, MAN 16): minute, player, outcome, xg, xgot, situation. Source ESPN match page (espn.co.uk). Derived numbers in `analysis.py` -> `derived.json` |
| `data/matches/manchester-united-arsenal-2026-12-20/_web_sources.json` | URLs fetched. www.espn.com team-stats is blocked by the proxy (403), so team stats come from BBC |
| `data/research/scrape_2652ddf5ea40.json` (`data.markdown`) | BBC Sport live page https://www.bbc.com/sport/football/live/c5j9mkye87kkt: summary, post-match quotes (Arteta, Pochettino, Fernandes, Micah Richards), Opta live-text facts, BBC reader player ratings, match report, analysis, scores, PL table, lineups, **Match Stats** (possession, xG, shots, SoT, box touches, saves, aerials, fouls, corners, passes, tackles, cards), head-to-head season stats |
| `data/research/scrape_f86e6ebe7104.json` | ESPN UK match page https://www.espn.co.uk/football/match/_/gameId/401879204/manchester-united-arsenal: scorers with minutes, formations, substitutions with minutes, match leaders (shots/SOG/xG per player), full-time commentary (xG 1.09 v 2.54) |
| `data/research/scrape_0ba37bde6ec7.json` | Sky Sports report https://www.skysports.com/football/news/13626285/...: Pochettino and Arteta quotes, "12 per cent of last-place-at-Christmas teams stayed up", United 49 goals conceded (all comps), 12 away games without a win |
| `data/research/search_2bf327d5718b.json` | Firecrawl search results (Sky + an ESPN live-blog snippet, truncated, not relied on) |
| `data/form/360.json` / `data/form/359.json` | ESPN results, last six in all competitions, refreshed 2026-12-20 (include this match). MUN `LLDWLL` (newest first), ARS `WWLDDD`, `gaps: []` for both |

## Facts available and where
- **Score and scorers (ESPN match page header):** Tzolis 7', Hincapie 32', Fernandes 45'+4' pen, Havertz 49', Fernandes 52'. Penalty: Gabriel on Maguire (BBC summary/report; Sky).
- **Team stats (BBC Match Stats, Opta):** possession ARS 49.1 / MUN 50.9; xG 1.09 / 2.54; shots 11 / 16; on target 6 / 6; box touches 26 / 30; saves 4 / 3; aerials won 17 / 14; fouls 11 / 12; corners 4 / 6; passes 481 / 503; won tackle % 60 / 41.7; yellows 2 / 4. xG open play 1.03 / 1.57, set play 0.06 / 0.18.
- **Shot map splits (derived.json):** ARS 1st half 9 shots 0.41 xG, 2nd half 2 shots 0.66 xG; MUN 1st half 7 shots 1.26 xG, 2nd half 9 shots 1.28 xG; Arsenal's goals at 7' (0.03 xG) and 32' (0.07 xG); Arsenal had 1 shot (0.02 xG) from 53' to full time; Fernandes 5 shots, 4 on target, 1.36 xG.
- **Substitutions (ESPN page):** ARS Eze for Madueke 75', Timber for White 75', Merino for Odegaard 83', Zubimendi for Guimaraes 83'. MUN Dorgu for Mount 45', Tielemans for Santos 66', Lacey for Mbeumo 78', Cunha for Mainoo 79', Zirkzee for Mazraoui 89'.
- **Cards:** only totals (yellows ARS 2, MUN 4, BBC Match Stats). Individual bookings are not in the cached pages.
- **Context (BBC report/analysis and live text; Sky):** United bottom of the league at Christmas, first time since 1936 (BBC); of 34 clubs bottom at this stage only four stayed up (BBC); Sky: 12 per cent of last-place-at-Christmas sides stayed up. Opta facts in BBC live text (single outlet): United's 11 points second fewest after 16 games since 1930-31; conceded in 19 successive games in all comps; 35 league goals conceded, joint-most at this stage since 1962-63. Sky: 49 goals conceded this season, most in Europe's top five leagues.
- **Quotes (BBC, Sky):** Arteta ("it became a basketball game"; penalty "never a penalty in this league"), Pochettino ("the team is alive"; bottom three "a disaster"), Fernandes ("We still conceded three goals. That's not good enough for us.").
- **Player ratings:** none official. BBC "Player of the match" block is a **BBC reader average** (White 6.65 top overall; Fernandes 5.73 top United; Zirkzee 3.93 and Mount 4.05 lowest United). Label best/worst as **Scout's pick**.

## Notes for the analyst
- BBC and ESPN agree on 11 v 16 shots and xG 1.09 v 2.54 (shot-map sum for Arsenal is 1.07; use BBC/ESPN text).
- BBC says Gabriel was "deemed to be holding Maguire"; both Arteta and Neville (Sky) call it soft. Do not use as an excuse line for United.
- Missing: individual cards, big chances (ESPN team-stats page blocked).
