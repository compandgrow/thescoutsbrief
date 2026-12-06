"""Athletic Club 1-1 Real Madrid (6 Dec 2026). Derived numbers from the ESPN shot map. Rerun: python3 analysis.py
Key event: Tchouaméni (RMA) red card 33' (BBC lineups / ESPN header) -> split shots before (0-33') and after (34'-end)."""
import json, re
S = json.load(open("shots_espn.json"))["shots"]
def minute(s): return int(re.match(r"(\d+)", s["minute"]).group(1))
SP = ("From Corner", "Set Piece", "Free Kick")
def agg(team, lo, hi):
    sh = [s for s in S if s["team"] == team and lo <= minute(s) <= hi]
    return {"shots": len(sh), "xg": round(sum(s["xg"] for s in sh), 2), "on_target": sum(s["outcome"] in ("Saved", "Goal") for s in sh),
            "blocked": sum(s["outcome"] == "Blocked" for s in sh), "off_target": sum(s["outcome"] == "Off Target" for s in sh),
            "goals": sum(s["outcome"] == "Goal" for s in sh), "xgot": round(sum(s["xgot"] for s in sh), 2),
            "set_piece_shots": sum(s["situation"] in SP for s in sh), "corner_shots": sum(s["situation"] == "From Corner" for s in sh),
            "set_piece_xg": round(sum(s["xg"] for s in sh if s["situation"] in SP), 2)}
# halves, and 11 v 11 (0-33') vs 11 v 10 (34'-end) after Tchouaméni's red card
out = {f"{t}_{k}": agg(t, lo, hi) for t in ("ATH", "RMA") for k, (lo, hi) in
       {"1st": (0, 45), "2nd": (46, 99), "all": (0, 99), "pre_red_0_33": (0, 33), "post_red_34_end": (34, 99),
        "after_mbappe_71_end": (71, 99)}.items()}
players = {}
for s in S:
    p = players.setdefault((s["player"], s["team"]), {"shots": 0, "xg": 0, "goals": 0, "on_target": 0})
    p["shots"] += 1; p["xg"] = round(p["xg"] + s["xg"], 2); p["goals"] += s["outcome"] == "Goal"; p["on_target"] += s["outcome"] in ("Saved", "Goal")
out["players_by_xg"] = sorted(([k[0], k[1], v["shots"], v["on_target"], v["xg"], v["goals"]] for k, v in players.items()), key=lambda r: -r[4])
out["goals"] = [[s["player"], s["team"], s["minute"], s["xg"], s["xgot"], s["situation"]] for s in S if s["outcome"] == "Goal"]
out["RMA_starters_with_0_shots"] = [p for p in ["Vinícius Júnior", "Y. Diomande", "E. Camavinga", "F. Valverde", "M. Cucurella", "T. Courtois"]
                                   if not any(s["player"] == p for s in S)]
out["ATH_best_chance_xg"] = max(s["xg"] for s in S if s["team"] == "ATH")
out["RMA_best_chance_xg"] = max(s["xg"] for s in S if s["team"] == "RMA")
json.dump(out, open("derived.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
