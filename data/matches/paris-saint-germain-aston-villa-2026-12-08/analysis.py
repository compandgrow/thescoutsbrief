"""Aston Villa 1-1 PSG (UCL league phase, 8 Dec 2026). Derived numbers from ESPN shot data (shots_espn.json, 33 shots).
Rerun: python3 analysis.py  (writes derived.json)"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s):
    m = re.match(r"(\d+)'(?:\+(\d+))?", s["minute"]); return int(m.group(1)) + (int(m.group(2)) / 100 if m.group(2) else 0)
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) < hi + 1]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh),
            "off_target": sum(s["outcome"] == "Off Target" for s in sh),
            "xgot": round(sum(s["xgot"] for s in sh), 2)}
out = {}
for t in ("AVL", "PSG"):
    out[f"{t}_all"] = agg(t, 0, 99)
    out[f"{t}_1H"] = agg(t, 0, 45)
    out[f"{t}_2H"] = agg(t, 46, 99)
    out[f"{t}_0_34"] = agg(t, 0, 34)          # before Goretzka 35'
    out[f"{t}_35_87"] = agg(t, 35, 87)        # Villa ahead
    out[f"{t}_0_87"] = agg(t, 0, 87)          # everything before Pacho 88'
    out[f"{t}_88_on"] = agg(t, 88, 99)
    out[f"{t}_0_73"] = agg(t, 0, 73)          # PSG double change 74' (Hernandez, Ndjantou)
    out[f"{t}_74_on"] = agg(t, 74, 99)
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"
    p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["biggest_chances"] = sorted(([s["n"], s["minute"], s["player"], s["team"], s["xg"], s["xgot"], s["outcome"]] for s in S), key=lambda r: -r[4])[:6]
psg = [s for s in S if s["team"] == "PSG"]
out["PSG_first_on_target"] = next(([s["n"], s["minute"], s["player"], s["outcome"]] for s in psg if s["outcome"] in ("Saved", "Goal")), None)
out["PSG_shots_before_first_on_target"] = sum(1 for s in psg if minute(s) < 88)
out["PSG_xg_before_goal"] = round(sum(s["xg"] for s in psg if minute(s) < 88), 2)
out["PSG_set_piece_or_corner_shots"] = [[s["minute"], s["player"], s["situation"], s["outcome"]] for s in psg if s["situation"] in ("From Corner", "Set Piece")]
out["PSG_fast_break_shots"] = [[s["minute"], s["player"], s["xg"], s["outcome"]] for s in psg if s["situation"] == "Fast Break"]
out["AVL_non_goal_xg"] = round(out["AVL_all"]["xg"] - 0.48, 2)
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
