"""Bayern Munich 1-0 SC Paderborn 07 (4 Dec 2026). Derived numbers from the ESPN shot map. Rerun: python3 analysis.py

NB: shots_espn.json `outcome` labels are misaligned for many shots (see _overview.md), so on-target is
derived from xGOT > 0 (gives 8 v 6, = ESPN team stats "Shots on Goal"), and the only goal is Olise 11'
(ESPN header). xG / xGOT / minute / player per shot match the cached page.
"""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(HERE, "shots_espn.json")))["shots"]


def minute(s):
    return int(re.match(r"(\d+)", s["minute"]).group(1))


def on_target(s):
    return (s.get("xgot") or 0) > 0


def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2),
            "xgot": round(sum(s.get("xgot") or 0 for s in sh), 2),
            "on_target": sum(on_target(s) for s in sh)}


out = {}
for t in ("MUN", "SCP"):
    out[f"{t}_all"] = agg(t, 0, 99)
    out[f"{t}_1st"] = agg(t, 0, 45)        # 45'+1' parses as 45 -> first half
    out[f"{t}_2nd"] = agg(t, 46, 99)
    out[f"{t}_after_59"] = agg(t, 60, 99)  # after Paderborn's double change at 59'
    out[f"{t}_after_78"] = agg(t, 79, 99)  # after Paderborn's 78' changes (Philippe, Mohr)

# Paderborn's best chances (xG) and what Ulreich faced
scp = sorted((s for s in S if s["team"] == "SCP"), key=lambda s: -s["xg"])
out["SCP_top_chances"] = [[s["player"], s["minute"], s["xg"], s.get("xgot")] for s in scp[:5]]
out["SCP_shots_xg_ge_0_19"] = sum(s["xg"] >= 0.19 for s in scp)
out["ulreich_xgot_faced"] = round(sum(s.get("xgot") or 0 for s in S if s["team"] == "SCP"), 2)
out["ulreich_goals_prevented"] = round(out["ulreich_xgot_faced"] - 0, 2)  # 0 conceded
out["noll_xgot_faced"] = round(sum(s.get("xgot") or 0 for s in S if s["team"] == "MUN"), 2)
out["noll_goals_prevented"] = round(out["noll_xgot_faced"] - 1, 2)          # 1 conceded

players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0.0, "on_target": 0})
    p["shots"] += 1
    p["xg"] = round(p["xg"] + s["xg"], 2)
    p["on_target"] += on_target(s)
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["xg"], v["on_target"]] for k, v in players.items()),
                              key=lambda r: -r[3])

json.dump(out, open(os.path.join(HERE, "derived.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
