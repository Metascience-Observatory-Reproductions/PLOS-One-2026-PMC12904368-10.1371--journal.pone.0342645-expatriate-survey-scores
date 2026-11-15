"""Regenerate the S2 File (pone.0342645.s002.xlsx, Sheet1) of PLOS One 21(2): e0342645 with NumPy.

One seeded stream, drawn in this order (NumPy's legacy RandomState, seed 42):
    Country  = choice(4 countries, 208)                 (equal probabilities)
    Gender   = choice(["Female", "Male"], 208, p=[.45, .55])
    Role     = choice(["Manager", "Employee"], 208, p=[.40, .60])
    9 scores = normal(4.8, 1.2, 208) each, in sheet order, rounded to 2 decimals, held in [1, 7]
Sector takes no draws: it is three contiguous blocks (45 Tourism, 53 Healthcare, 110 University).

Writes compare.csv; exits non-zero unless every generated cell equals the published one.
No rngdetect needed.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PUB = HERE / "PLOS-One-2026-PMC12904368-10.1371--journal.pone.0342645-expatriate-survey-scores.csv"
SCORES = ["METACOG", "COG", "MOT", "BEH", "POS", "IE", "LP", "TRN", "EWA"]   # sheet column order
N = 208

rows = list(csv.DictReader(open(PUB, encoding="utf-8")))
assert len(rows) == N

rs = np.random.RandomState(42)
country = rs.choice(["Saudi Arabia", "UAE", "Oman", "Qatar"], N)
gender = rs.choice(["Female", "Male"], N, p=[0.45, 0.55])
role = rs.choice(["Manager", "Employee"], N, p=[0.40, 0.60])
raw = {c: rs.normal(4.8, 1.2, N) for c in SCORES}                  # exact draws, before rounding
sector = np.array(["Tourism"] * 45 + ["Healthcare"] * 53 + ["University"] * 110)   # no draws

gen_cat = {"Sector": sector, "Country": country, "Gender": gender, "Role": role}
fields = ["Row"]
for c in gen_cat:
    fields += [f"{c}_published", f"{c}_generated"]
for c in SCORES:
    fields += [f"{c}_published", f"{c}_generated", f"{c}_diff"]
fields.append("held_at_bound")

out = []
ok = {"country": 0, "gender": 0, "role": 0, "scores": 0, "sector": 0}
n_clip = 0
for i, r in enumerate(rows):
    o = {"Row": r["Row"]}
    for c, g in gen_cat.items():
        o[f"{c}_published"], o[f"{c}_generated"] = r[c], str(g[i])
        ok[c.lower()] += r[c] == str(g[i])
    held = []
    for c in SCORES:
        pub, g = float(r[c]), float(raw[c][i])
        o[f"{c}_published"], o[f"{c}_generated"] = r[c], repr(g)
        d = pub - g
        o[f"{c}_diff"] = "0" if d == 0 else f"{d:.2e}"
        printed = min(max(round(g, 2), 1.0), 7.0)           # round to 2 decimals, held in 1..7
        if printed != round(g, 2):
            held.append(c)
        ok["scores"] += abs(printed - pub) < 1e-9
    n_clip += len(held)
    o["held_at_bound"] = " ".join(held)
    out.append(o)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fields)
    w.writeheader()
    w.writerows(out)

n_score = N * len(SCORES)
print(f"Sector (three fixed blocks, no draws): {ok['sector']} of {N} labels match")
print(f"Country: {ok['country']} of {N} cells reproduced")
print(f"Gender: {ok['gender']} of {N} cells reproduced")
print(f"Role: {ok['role']} of {N} cells reproduced")
print(f"Scores: {ok['scores']} of {n_score} cells reproduced ({n_clip} of them held at the bound 7.0 or 1.0)")
total = ok["country"] + ok["gender"] + ok["role"] + ok["scores"]
n = 3 * N + n_score
print(f"\n{total} of {n} generated cells reproduced (Country, Gender, Role and nine score columns).")
sys.exit(0 if total == n and ok["sector"] == N else 1)
