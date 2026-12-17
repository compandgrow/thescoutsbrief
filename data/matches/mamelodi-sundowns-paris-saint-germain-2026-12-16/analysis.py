"""PSG 2-0 Mamelodi Sundowns (FIFA Intercontinental Cup final, 2026-12-16). Rerun from repo root:
python3 data/matches/mamelodi-sundowns-paris-saint-germain-2026-12-16/analysis.py
Reads only cached pages in data/research/ and data/form/. Writes derived.json next to this file."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../.."))
bbc = json.load(open(f"{ROOT}/data/research/scrape_c7dbf3425147.json"))["data"]["markdown"]
live = bbc[bbc.index("## Live Text"):]
# live text items: "Attempt ..." / "Goal!" lines for PSG, with minute
items = re.findall(r"at ([\d ]+(?:minutes?(?: plus \d+)?)) (\d+(?:\'\+\d+|\'))\s+(.*?)(?=\n\d\d\. ###|\Z)", live, re.S)
att = []
for _, minute, body in items:
    b = " ".join(body.split())
    if re.match(r"(Attempt (saved|missed|blocked)|Goal!)", b) and "Paris Saint Germain" in b:
        who = re.search(r"\) ?|", b)
        name = re.search(r"(?:Goal! Paris Saint Germain \d, Mamelodi Sundowns \d\. |Attempt \w+\. )([^()]+?) \(Paris", b).group(1)
        assist = re.search(r"Assisted by ([^.]+?)(?: following|\.|$)", b)
        att.append({"minute": minute, "player": name, "assist": assist.group(1) if assist else None, "goal": b.startswith("Goal!")})
subs_on = {"Godts", "Ruiz", "Ndjantou", "Akliouche"}  # ESPN match page substitutions, PSG: first name listed = player on (confirmed by BBC for 84')
sub_inv = [a for a in att if a["player"].split()[-1] in subs_on or (a["assist"] or "").split()[-1] in subs_on]
form = {}
for i in (160, 7084):
    d = json.load(open(f"{ROOT}/data/form/{i}.json")); form[i] = {"run": d["run_newest_first"], "W": d["wins"], "D": d["draws"], "L": d["losses"], "gaps": d["gaps"]}
psg = json.load(open(f"{ROOT}/data/form/160.json"))["last"]
out = {"psg_attempts_79_to_90plus5": att, "n_attempts": len(att), "attempts_by_subs": sum(a["player"].split()[-1] in subs_on for a in att),
       "attempts_involving_a_sub_as_shooter_or_assister": len(sub_inv), "form": form,
       "psg_2_0_wins_in_last_6": sum(g["score"] == "2-0" and g["result"] == "W" for g in psg)}
json.dump(out, open(f"{HERE}/derived.json", "w"), indent=1); print(json.dumps(out, indent=1))
