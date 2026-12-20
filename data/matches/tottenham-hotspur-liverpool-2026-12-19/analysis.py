"""Liverpool 2-1 Tottenham Hotspur (19 Dec 2026). Derived from the ESPN shot map (shots_espn.json).
Run from this folder: python3 analysis.py"""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def mins(s):
    m = re.match(r"(\d+)'(?:\+(\d+))?", s["minute"]); return int(m.group(1)) + (int(m.group(2) or 0) / 100)
for s in S: s["m"] = mins(s)
out = {}
for t in ("LIV", "TOT"):
    sh = [s for s in S if s["team"] == t]
    h1 = [s for s in sh if s["m"] < 46]; h2 = [s for s in sh if s["m"] >= 46]
    out[t] = {"shots": len(sh), "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh), "xg": round(sum(s["xg"] for s in sh), 2),
              "h1_shots": len(h1), "h1_xg": round(sum(s["xg"] for s in h1), 2),
              "h2_shots": len(h2), "h2_xg": round(sum(s["xg"] for s in h2), 2),
              "xg_ex_best": round(sum(s["xg"] for s in sh) - max(s["xg"] for s in sh), 2), "best_shot": max(sh, key=lambda s: s["xg"])}
pl = {}
for s in S:
    p = pl.setdefault((s["player"], s["team"]), {"shots": 0, "on_target": 0, "goals": 0, "xg": 0.0})
    p["shots"] += 1; p["on_target"] += s["outcome"] in ("Saved", "Goal"); p["goals"] += s["outcome"] == "Goal"; p["xg"] = round(p["xg"] + s["xg"], 2)
out["players"] = {f"{k[0]} ({k[1]})": v for k, v in sorted(pl.items(), key=lambda kv: -kv[1]["shots"])[:10]}
out["goals"] = [[s["player"], s["team"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["tot_first_half_by_minute_1"] = [[s["player"], s["xg"], s["outcome"]] for s in S if s["minute"] == "1'"]
out["tot_shots_after_83"] = sum(s["team"] == "TOT" and s["m"] > 83 for s in S)
out["tot_shots_after_83_xg"] = round(sum(s["xg"] for s in S if s["team"] == "TOT" and s["m"] > 83), 2)
out["tot_shots_after_55"] = sum(s["team"] == "TOT" and s["m"] > 55 for s in S)
out["liv_shots_after_55"] = sum(s["team"] == "LIV" and s["m"] > 55 for s in S)
solanke = [s for s in S if s["player"] == "D. Solanke"]
out["solanke"] = {"shots": len(solanke), "xg": round(sum(s["xg"] for s in solanke), 2), "on_target": sum(s["outcome"] in ("Saved","Goal") for s in solanke), "detail": [[s["minute"], s["xg"], s["outcome"]] for s in solanke]}
json.dump(out, open("derived.json", "w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str))
