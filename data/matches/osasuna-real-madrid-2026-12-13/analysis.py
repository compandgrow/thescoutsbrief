"""Real Madrid 5-0 Osasuna (13 Dec 2026). Derived numbers from ESPN shot map. Rerun: python3 analysis.py"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2), "xgot": round(sum(s["xgot"] for s in sh), 2),
            "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh), "goals": sum(s["outcome"] == "Goal" for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh)}
out = {k: agg(t, lo, hi) for k, t, lo, hi in [("RMA_1st","RMA",0,45),("RMA_2nd","RMA",46,99),("OSA_1st","OSA",0,45),("OSA_2nd","OSA",46,99),("RMA_all","RMA",0,99),("OSA_all","OSA",0,99)]}
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "sot": 0, "goals": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"; p["sot"] += s["outcome"] in ("Saved", "Goal")
out["players"] = sorted(([k[0], k[1], v["shots"], v["sot"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["rma_xg_excl_pen"] = round(out["RMA_all"]["xg"] - 0.79, 2)
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
