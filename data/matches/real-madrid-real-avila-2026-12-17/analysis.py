"""Real Avila 1-3 Real Madrid (17 Dec 2026). Derived numbers from ESPN shot map. Rerun: python3 analysis.py"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi and s["player"] != "A. Lunin"]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2), "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh)}
out = {k: agg(t, lo, hi) for k, t, lo, hi in [("AVI_1st","AVI",0,45),("AVI_2nd","AVI",46,99),("RMA_1st","RMA",0,45),("RMA_2nd","RMA",46,99),("AVI_all","AVI",0,99),("RMA_all","RMA",0,99)]}
out["RMA_1st_to_44"] = agg("RMA",0,44)
out["lunin_og_entries"] = [s for s in S if s["situation"] and "Goal" == s["outcome"] and s["team"]=="AVI" or s["player"]=="Andriy Lunin"]
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[3])
out["penalty"] = [s for s in S if s["xg"] >= 0.7]
json.dump(out, open("derived.json", "w"), indent=1)
print(json.dumps(out, indent=1))
