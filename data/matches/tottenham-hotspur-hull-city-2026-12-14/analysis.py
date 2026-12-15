"""Hull City 2-0 Tottenham Hotspur (14 Dec 2026). Derived from the ESPN shot map (shots_espn.json).
Run from this folder: python3 analysis.py"""
import json
S = json.load(open("shots_espn.json"))["shots"]
out = {}
for t in ("HUL", "TOT"):
    sh = [s for s in S if s["team"] == t]
    out[t] = {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2)}
mc = [s for s in S if s["player"] == "O. McBurnie"]
out["mcburnie"] = {"shots": len(mc), "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in mc),
                   "goals": sum(s["outcome"] == "Goal" for s in mc), "xg": round(sum(s["xg"] for s in mc), 2),
                   "penalty_xg": [s["xg"] for s in mc if s["situation"] == "Penalty"], "last_shot_minute": mc[-1]["minute"]}
out["goals"] = [[s["player"], s["team"], s["minute"], s["situation"]] for s in S if s["outcome"] == "Goal"]
json.dump(out, open("derived.json", "w"), indent=1)
print(json.dumps(out, indent=1))
