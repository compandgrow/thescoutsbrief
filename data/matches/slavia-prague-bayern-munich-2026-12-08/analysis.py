"""Bayern Munich 3-5 Slavia Prague (UCL, 8 Dec 2026). Derived numbers from the ESPN shot map. Rerun: python3 analysis.py

Outcome labels in shots_espn.json are consistent this time (goals match the ESPN header); on-target is still
derived from xGOT > 0 (gives 9 v 5 = ESPN/BBC "Shots on target"). Goal list from the ESPN header.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(HERE, "shots_espn.json")))["shots"]


def minute(s):
    return int(re.match(r"(\d+)", s["minute"]).group(1))


def on_target(s):
    return (s.get("xgot") or 0) > 0


def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "xgot": round(sum(s.get("xgot") or 0 for s in sh), 2),
            "on_target": sum(on_target(s) for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh)}


out = {}
for t in ("MUN", "SLP"):
    out[f"{t}_all"] = agg(t, 0, 99)
    out[f"{t}_1st"] = agg(t, 0, 45)        # 45'+1' parses as 45 -> first half
    out[f"{t}_2nd"] = agg(t, 46, 99)       # after Bayern's half-time double change (Brown, Codjo-Evora)

# Slavia finishing: goals per shot / on target, xG v goals
slp = out["SLP_all"]
out["SLP_goals_minus_xg"] = round(slp["goals"] - slp["xg"], 2)
out["SLP_conversion_pct"] = round(100 * slp["goals"] / slp["shots"], 1)
out["SLP_shots"] = [[s["player"], s["minute"], s["xg"], s.get("xgot"), s["outcome"]] for s in S if s["team"] == "SLP"]
out["SLP_biggest_chance"] = max((s["xg"] for s in S if s["team"] == "SLP"))
out["SLP_goals_from_shots_under_0_10_xg"] = sum(1 for s in S if s["team"] == "SLP" and s["outcome"] == "Goal" and s["xg"] < 0.10)
out["ulreich_xgot_faced"] = round(sum(s.get("xgot") or 0 for s in S if s["team"] == "SLP"), 2)
out["ulreich_goals_prevented"] = round(out["ulreich_xgot_faced"] - 5, 2)
out["markovic_xgot_faced"] = round(sum(s.get("xgot") or 0 for s in S if s["team"] == "MUN"), 2)
out["markovic_goals_prevented"] = round(out["markovic_xgot_faced"] - 3, 2)
out["MUN_minus_SLP_shots"] = out["MUN_all"]["shots"] - out["SLP_all"]["shots"]
out["MUN_shots_per_goal"] = round(out["MUN_all"]["shots"] / 3, 2)

players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0.0, "on_target": 0, "goals": 0})
    p["shots"] += 1
    p["xg"] = round(p["xg"] + s["xg"], 2)
    p["on_target"] += on_target(s)
    p["goals"] += s["outcome"] == "Goal"
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["xg"], v["on_target"], v["goals"]] for k, v in players.items()),
                              key=lambda r: -r[3])

json.dump(out, open(os.path.join(HERE, "derived.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
