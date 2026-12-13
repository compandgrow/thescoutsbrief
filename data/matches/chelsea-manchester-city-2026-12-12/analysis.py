"""Man City 3-3 Chelsea (12 Dec 2026). Derived numbers from ESPN shot map (shots_espn.json). Rerun: python3 analysis.py"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def is_own(s): return s["situation"] == "Own Goal"
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi and not is_own(s)]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh), "blocked": sum(s["outcome"] == "Blocked" for s in sh)}
# ESPN lists Colwill's 84' own goal under CHE with situation "Own Goal": it is a City goal, excluded from Chelsea shots.
out = {"MNC_1st": agg("MNC", 0, 45), "MNC_2nd": agg("MNC", 46, 99), "CHE_1st": agg("CHE", 0, 45), "CHE_2nd": agg("CHE", 46, 99),
       "MNC_all": agg("MNC", 0, 99), "CHE_all": agg("CHE", 0, 99),
       "own_goal_rows": [s for s in S if is_own(s)]}
# first-half = minutes 1-45 incl. stoppage (45'+6' parses as 45)
players = {}
for s in S:
    if is_own(s): continue
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[3])
out["haaland_shots"] = [[s["minute"], s["outcome"], s["xg"]] for s in S if s["player"] == "E. Haaland"]
json.dump(out, open("derived.json", "w"), indent=1)
print(json.dumps(out, indent=1))
