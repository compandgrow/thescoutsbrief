"""Chelsea 3-0 Liverpool (5 Dec 2026, PL). Derived numbers from the ESPN shot map (shots_espn.json).
Barcola (LIV) sent off 60' (second yellow; BBC line-ups). Rerun: python3 analysis.py"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s):
    m = re.match(r"(\d+)'(?:\+(\d+))?", s["minute"]); return int(m.group(1))
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "off_target": sum(s["outcome"] == "Off Target" for s in sh)}
out = {}
for t in ("CHE", "LIV"):
    out[f"{t}_all"] = agg(t, 0, 99)
    out[f"{t}_1H"] = agg(t, 0, 45)            # 45'+n parses as 45
    out[f"{t}_2H"] = agg(t, 46, 99)
    out[f"{t}_11v11_0_59"] = agg(t, 0, 59)    # Barcola sent off 60'
    out[f"{t}_after_red_60_on"] = agg(t, 60, 99)
    out[f"{t}_after_1st_minute"] = agg(t, 2, 99)
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"
    p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["biggest_chances"] = sorted(([s["n"], s["minute"], s["player"], s["team"], s["xg"], s["xgot"], s["outcome"]] for s in S), key=lambda r: -r[4])[:6]
out["LIV_on_target_list"] = [[s["minute"], s["player"], s["xg"]] for s in S if s["team"] == "LIV" and s["outcome"] in ("Saved", "Goal")]
out["LIV_best_chance_xg"] = max(s["xg"] for s in S if s["team"] == "LIV")
out["CHE_sub_goals"] = [[s["minute"], s["player"], s["xg"]] for s in S if s["team"] == "CHE" and s["outcome"] == "Goal" and s["pos"] == "Substitute"]
out["CHE_subs_xg"] = round(sum(s["xg"] for s in S if s["team"] == "CHE" and s["pos"] == "Substitute"), 2)
out["LIV_xg_without_isak_wirtz_etc_note"] = "LIV total 0.65 xG on ESPN header; shot-map sum below"
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
