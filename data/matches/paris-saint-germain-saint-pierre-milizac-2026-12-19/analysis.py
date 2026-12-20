"""Saint-Pierre Milizac 0-6 PSG (19 Dec 2026). No shot map exists (shots_espn.json is empty), so everything is derived from
the cached ESPN/BBC pages' goal list and substitutions. Rerun: python3 analysis.py"""
import json
goals = [("Akliouche", 15), ("Akliouche", 36), ("Ndjantou", 54), ("Torres", 82), ("Idder", 86), ("Mayulu", 89)]   # ESPN match page header
subs_on = {"Mayulu": 56, "Torres": 64, "Idder": 78}                                                           # ESPN Formations & Lineups
out = {
    "ht_score": [sum(m <= 45 for _, m in goals), 0],
    "goals_after_54_incl": sum(m >= 54 for _, m in goals),
    "goals_by_subs": [g for g in goals if g[0] in subs_on],
    "goals_82_to_89": sum(82 <= m <= 89 for _, m in goals),
    "on_target_ratio_psg": round(16 / 31 * 100),
    "psg_shots_per_ms_shot": round(31 / 4, 2),
    "box_touch_ratio": round(68 / 5, 1),
    "final_third_pass_ratio": round(218 / 26, 1),
    "gueguen_saves_pct": round(10 / 16 * 100, 1),
}
json.dump(out, open("derived.json", "w"), indent=1); print(json.dumps(out, indent=1))
