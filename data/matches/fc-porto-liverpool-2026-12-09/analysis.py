"""Liverpool 1-2 FC Porto (Champions League league phase, 9 Dec 2026). Derived numbers from the ESPN shot map.
Rerun: python3 analysis.py
shots_espn.json has all 35 of ESPN's shots (cached ESPN match page data/research/scrape_51a96f2e1466.json).
On target (shot map) = outcome Saved or Goal. First half = minutes <= 45 (incl. stoppage), second half = 46+.
Windows: Wirtz goal 60', Liverpool double change 65' (Isak for Koumas, Munoz for Ngumoha), Pepe goal 80', Sainz goal 89'."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("shots_espn.json"))["shots"]
assert len(S) == 35
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(sh):
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "xgot": round(sum(s["xgot"] for s in sh), 2),
            "on_target_shotmap": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "off_target": sum(s["outcome"] == "Off Target" for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh)}
out = {}
for t in ("LIV", "FCP"):
    ts = [s for s in S if s["team"] == t]
    out[f"{t}_all"] = agg(ts)
    out[f"{t}_1st"] = agg([s for s in ts if minute(s) <= 45])
    out[f"{t}_2nd"] = agg([s for s in ts if minute(s) >= 46])
    out[f"{t}_before_60"] = agg([s for s in ts if minute(s) < 60])
    out[f"{t}_60_to_79"] = agg([s for s in ts if 60 <= minute(s) <= 79])
    out[f"{t}_80_on"] = agg([s for s in ts if minute(s) >= 80])
    out[f"{t}_after_wirtz_goal"] = agg([s for s in ts if minute(s) > 60 or (minute(s) == 60 and s["outcome"] != "Goal")])
out["goals"] = [[s["n"], s["player"], s["team"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["biggest_chance"] = max(([s["player"], s["team"], s["minute"], s["xg"], s["outcome"]] for s in S), key=lambda r: r[3])
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0, "xgot": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["xgot"] = round(p["xgot"] + s["xgot"], 2)
    p["goals"] += s["outcome"] == "Goal"; p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["xgot"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["finishing_goals_minus_xg"] = {t: round(out[f"{t}_all"]["goals"] - out[f"{t}_all"]["xg"], 2) for t in ("LIV", "FCP")}
fcp = [s for s in S if s["team"] == "FCP"]
out["FCP_goal_xg_sum"] = round(sum(s["xg"] for s in fcp if s["outcome"] == "Goal"), 2)
out["FCP_on_target_list"] = [[s["player"], s["minute"], s["xg"], s["outcome"]] for s in fcp if s["outcome"] in ("Saved", "Goal")]
out["LIV_koumas_37_xg"] = next(s["xg"] for s in S if s["player"] == "L. Koumas" and s["minute"] == "37'")
# ESPN team stats (scrape_5a9bc016f627.json): touches in opp box 43/20, shots 21/14; BBC Opta successful final-third passes 133/47
out["box_touches_ratio_LIV_per_FCP"] = round(43 / 20, 1)
out["final_third_passes_ratio_LIV_per_FCP"] = round(133 / 47, 1)
json.dump(out, open("derived.json", "w"), indent=1)
print(json.dumps(out, indent=1))
