"""Manchester United 1-1 RB Leipzig (Champions League league phase, 8 Dec 2026). Derived numbers from the ESPN shot map.
Rerun: python3 analysis.py
shots_espn.json has all 36 of ESPN's shots (cached ESPN match page data/research/scrape_7468d29ad23c.json).
On target (shot map) = outcome Saved or Goal. First half = minutes <= 45 (incl. stoppage), second half = 46+.
Windows: United's double change at 53' (Dalot for Shaw, Dorgu for Zirkzee) and 75' (Maguire for Mazraoui, Fletcher for Cunha)."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("shots_espn.json"))["shots"]
assert len(S) == 36
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(sh):
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "xgot": round(sum(s["xgot"] for s in sh), 2),
            "on_target_shotmap": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "off_target": sum(s["outcome"] == "Off Target" for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh)}
out = {}
for t in ("MAN", "RBL"):
    ts = [s for s in S if s["team"] == t]
    out[f"{t}_all"] = agg(ts)
    out[f"{t}_1st"] = agg([s for s in ts if minute(s) <= 45])
    out[f"{t}_2nd"] = agg([s for s in ts if minute(s) >= 46])
    out[f"{t}_1_to_53"] = agg([s for s in ts if minute(s) <= 53])
    out[f"{t}_54_to_74"] = agg([s for s in ts if 54 <= minute(s) <= 74])
    out[f"{t}_75_on"] = agg([s for s in ts if minute(s) >= 75])
    out[f"{t}_before_goal_33"] = agg([s for s in ts if minute(s) < 33])
out["goals"] = [[s["n"], s["player"], s["team"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
# which Leipzig shot was the equaliser
rbl = [s for s in S if s["team"] == "RBL"]
out["RBL_goal_shot_number"] = next(i + 1 for i, s in enumerate(rbl) if s["outcome"] == "Goal")
out["RBL_xg_before_goal_shot"] = round(sum(s["xg"] for s in rbl[:out["RBL_goal_shot_number"] - 1]), 2)
out["RBL_xg_after_53"] = round(sum(s["xg"] for s in rbl if minute(s) >= 54), 2)
out["RBL_shots_after_53"] = sum(1 for s in rbl if minute(s) >= 54)
out["MAN_xg_before_75"] = round(sum(s["xg"] for s in S if s["team"] == "MAN" and minute(s) < 75), 2)
out["RBL_shots_xg_ge_0.2"] = [[s["player"], s["minute"], s["xg"], s["outcome"]] for s in rbl if s["xg"] >= 0.2]
out["biggest_chance"] = max(([s["player"], s["team"], s["minute"], s["xg"], s["outcome"]] for s in S), key=lambda r: r[3])
out["MAN_shots_list"] = [[s["n"], s["player"], s["minute"], s["xg"], s["xgot"], s["outcome"]] for s in S if s["team"] == "MAN"]
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0, "xgot": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["xgot"] = round(p["xgot"] + s["xgot"], 2)
    p["goals"] += s["outcome"] == "Goal"; p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["xgot"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["finishing_goals_minus_xg"] = {t: round(out[f"{t}_all"]["goals"] - out[f"{t}_all"]["xg"], 2) for t in ("MAN", "RBL")}
# ESPN team stats (scrape_d2834ce0df49.json): shots 8/28, inside box 7/20, touches in opp box 18/46
out["shots_ratio_RBL_per_MAN"] = round(28 / 8, 1)
out["box_touches_ratio_RBL_per_MAN"] = round(46 / 18, 1)
out["RBL_shots_off_target_or_blocked"] = out["RBL_all"]["off_target"] + out["RBL_all"]["blocked"]
json.dump(out, open("derived.json", "w"), indent=1)
print(json.dumps(out, indent=1))
