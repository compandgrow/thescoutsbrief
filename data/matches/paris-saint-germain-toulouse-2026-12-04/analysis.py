"""Toulouse 0-2 PSG (4 Dec 2026). Derived numbers from ESPN shot data (shots_espn.json; own goal 15' excluded, it has no xG).
Rerun: python3 analysis.py"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "off_target": sum(s["outcome"] == "Off Target" for s in sh)}
out = {}
for t in ("PSG", "TOU"):
    out[f"{t}_all"] = agg(t, 0, 99)
    out[f"{t}_1H"] = agg(t, 0, 45)          # 45'+1' parses as 45
    out[f"{t}_2H"] = agg(t, 46, 99)
    out[f"{t}_0_30"] = agg(t, 0, 30)        # up to Torres' 30' goal (2-0)
    out[f"{t}_31_on"] = agg(t, 31, 99)      # after PSG led 2-0
    out[f"{t}_before_59"] = agg(t, 0, 58)   # Dembele off 59'
    out[f"{t}_59_on"] = agg(t, 59, 99)
    out[f"{t}_11v11_to_63"] = agg(t, 0, 63)   # Mayulu sent off 64' (psg.fr match report)
    out[f"{t}_10v11_64_on"] = agg(t, 64, 99)
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"
    p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["biggest_chances"] = sorted(([s["n"], s["minute"], s["player"], s["team"], s["xg"], s["xgot"], s["outcome"]] for s in S), key=lambda r: -r[4])[:5]
out["PSG_set_piece_shots"] = sum(s["situation"] in ("From Corner", "Set Piece") for s in S if s["team"] == "PSG")
out["PSG_outside_box_note"] = "ESPN team stats: PSG 8 of 18 attempts from outside the box"
out["PSG_xg_conversion"] = {"goal_xg_torres": 0.21, "non_goal_xg": round(out["PSG_all"]["xg"] - 0.21, 2)}
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
