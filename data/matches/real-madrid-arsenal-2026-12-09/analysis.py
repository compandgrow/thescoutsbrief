"""Arsenal 2-4 Real Madrid (Champions League league phase, 9 Dec 2026). Derived numbers from the ESPN shot map.
Rerun: python3 analysis.py
shots_espn.json has all 28 of ESPN's shots (cached ESPN match page data/research/scrape_c5a82e300dc4.json).
On target (shot map) = outcome Saved or Goal. First half = minutes <= 45 (incl. stoppage), second half = 46+.
Arsenal's half-time double change (Saliba for Konsa, Guimaraes for Lewis-Skelly) splits the match into halves."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("shots_espn.json"))["shots"]
assert len(S) == 28
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(sh):
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "xgot": round(sum(s["xgot"] for s in sh), 2),
            "on_target_shotmap": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "off_target": sum(s["outcome"] == "Off Target" for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh)}
out = {}
for t in ("ARS", "RMA"):
    ts = [s for s in S if s["team"] == t]
    out[f"{t}_all"] = agg(ts)
    out[f"{t}_1st"] = agg([s for s in ts if minute(s) <= 45])
    out[f"{t}_2nd"] = agg([s for s in ts if minute(s) >= 46])
    out[f"{t}_first_20min"] = agg([s for s in ts if minute(s) <= 20])
    out[f"{t}_set_piece_or_corner"] = agg([s for s in ts if s["situation"] in ("Set Piece", "From Corner")])
    out[f"{t}_fast_break"] = agg([s for s in ts if s["situation"] == "Fast Break"])
out["goals"] = [[s["n"], s["player"], s["team"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
rma = [s for s in S if s["team"] == "RMA"]
out["RMA_goals_xg_sum"] = round(sum(s["xg"] for s in rma if s["outcome"] == "Goal"), 2)
out["RMA_shots_to_4_goals"] = next(i + 1 for i, s in enumerate(rma) if sum(x["outcome"] == "Goal" for x in rma[:i + 1]) == 4)
out["RMA_shots_by_first_4_min"] = sum(1 for s in rma if minute(s) <= 4)
out["biggest_chance"] = max(([s["player"], s["team"], s["minute"], s["xg"], s["outcome"]] for s in S), key=lambda r: r[3])
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0, "xgot": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["xgot"] = round(p["xgot"] + s["xgot"], 2)
    p["goals"] += s["outcome"] == "Goal"; p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["xgot"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["finishing_goals_minus_xg"] = {t: round(out[f"{t}_all"]["goals"] - out[f"{t}_all"]["xg"], 2) for t in ("ARS", "RMA")}
# ESPN team stats (scrape_8233158d818f.json): shots 17/11, on goal 3/6, touches in opp box 50/23, duels won 22/43 (match page)
out["ARS_shots_per_goal"] = round(17 / 2, 1)
out["RMA_shots_per_goal"] = round(11 / 4, 2)
out["ARS_box_touches_per_RMA"] = round(50 / 23, 1)
out["duels_won_ratio_RMA_per_ARS"] = round(43 / 22, 2)
out["ARS_shots_on_target_pct"] = round(3 / 17 * 100)
out["RMA_shots_on_target_pct"] = round(6 / 11 * 100)
# ESPN player stats (scrape_47d29850baf3.json), ARS 2nd-half subs vs RMA
out["Mbappe_goals_per_SOG"] = "2 of 3"
json.dump(out, open("derived.json", "w"), indent=1)
print(json.dumps(out, indent=1))
