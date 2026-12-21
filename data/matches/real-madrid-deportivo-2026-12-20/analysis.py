"""Deportivo 0-3 Real Madrid (20 Dec 2026). Derived numbers from ESPN shot map. Rerun: python3 analysis.py"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2), "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh), "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "xgot": round(sum(s["xgot"] for s in sh), 2)}
out = {t + "_" + n: agg(t, lo, hi) for t in ("RMA", "DEP") for n, lo, hi in (("1st", 0, 45), ("2nd", 46, 99), ("all", 0, 99))}
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[3])
out["goals"] = [[s["minute"], s["player"], s["team"], s["xg"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["dep_saved_shots"] = [[s["minute"], s["player"], s["xg"], s["xgot"]] for s in S if s["team"] == "DEP" and s["outcome"] == "Saved"]
json.dump(out, open("derived.json", "w"), indent=1)
print(json.dumps(out, indent=1))
