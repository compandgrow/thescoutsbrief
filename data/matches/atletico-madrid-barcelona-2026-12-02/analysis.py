"""Barcelona 2-1 Atlético Madrid (2 Dec 2026). Derived numbers from the ESPN shot map. Rerun: python3 analysis.py"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
def agg(team, lo, hi, sh=None):
    sh = [s for s in (sh or S) if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh)}
# "45'+N" would be first half; "90'+N" parses as 90 (second half). No 45'+ shots in this match.
out = {}
for t in ("BAR", "ATM"):
    out[f"{t}_1st"] = agg(t, 0, 45); out[f"{t}_2nd"] = agg(t, 46, 99); out[f"{t}_all"] = agg(t, 0, 99)
    out[f"{t}_open_play_xg"] = round(sum(s["xg"] for s in S if s["team"] == t and s["situation"] != "Penalty"), 2)
    out[f"{t}_set_piece_shots"] = sum(1 for s in S if s["team"] == t and s["situation"] in ("From Corner", "Set Piece", "Free Kick"))
    # before Atlético's goal (88')
    out[f"{t}_before_88"] = agg(t, 0, 87)
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "on_target": 0, "goals": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2)
    p["on_target"] += s["outcome"] in ("Saved", "Goal"); p["goals"] += s["outcome"] == "Goal"
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["ATM_highest_xg_shot"] = max((s for s in S if s["team"] == "ATM"), key=lambda s: s["xg"])
out["ATM_shots_xg_ge_0.10"] = sum(1 for s in S if s["team"] == "ATM" and s["xg"] >= 0.10)
out["BAR_shots_xg_ge_0.10"] = sum(1 for s in S if s["team"] == "BAR" and s["xg"] >= 0.10)
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))

# Atlético's double change at 53' (Cardoso for Barrios, David for Lee Kang-In): before vs after
split = {}
for t in ("BAR", "ATM"):
    split[t] = {"before_53": agg(t, 0, 52), "from_53": agg(t, 53, 99)}
out["split_53"] = split
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(split, indent=1))
