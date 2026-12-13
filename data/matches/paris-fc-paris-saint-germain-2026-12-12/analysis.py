"""PSG 2-0 Paris FC (12 Dec 2026, Ligue 1). Derived numbers from ESPN shot map. Rerun: python3 analysis.py"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(team, lo, hi, pred=lambda s: True):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi and pred(s)]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2), "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh), "goals": sum(s["outcome"] == "Goal" for s in sh)}
out = {}
for t in ("PSG", "PAR"):
    out[t + "_all"] = agg(t, 0, 99)
    out[t + "_1st"] = agg(t, 0, 45)
    out[t + "_2nd"] = agg(t, 46, 99)
out["PSG_ex_pen"] = agg("PSG", 0, 99, lambda s: s["situation"] != "Penalty")
out["PSG_big_xg_shots(>=0.3)"] = [[s["player"], s["minute"], s["xg"], s["outcome"]] for s in S if s["team"] == "PSG" and s["xg"] >= 0.3]
out["PAR_big_xg_shots(>=0.2)"] = [[s["player"], s["minute"], s["xg"], s["outcome"]] for s in S if s["team"] == "PAR" and s["xg"] >= 0.2]
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"; p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["xg"], v["goals"], v["on_target"]] for k, v in players.items()), key=lambda r: -r[3])
# ESPN team-stat rows (cached page, typed from team-stats section) and BBC rows
out["xg_total_vs_xg_after_goal2"] = {"PSG_shots_after_42": agg("PSG", 43, 99), "PAR_shots_after_42": agg("PAR", 43, 99)}
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
