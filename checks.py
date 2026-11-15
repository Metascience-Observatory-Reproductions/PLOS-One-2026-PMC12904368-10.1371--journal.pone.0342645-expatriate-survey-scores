"""Consistency checks that need no generator (except the p-interval check, which reuses seed 42).

Run: python checks.py
Compares the S2 workbook with what the paper prints: Table 1, the Results text and Table 2.
"""
import csv
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "PLOS-One-2026-PMC12904368-10.1371--journal.pone.0342645-expatriate-survey-scores.csv", encoding="utf-8")))
SC = ["METACOG", "COG", "MOT", "BEH", "POS", "IE", "LP", "TRN", "EWA"]
X = {c: np.array([float(r[c]) for r in rows]) for c in SC}
N = len(rows)


def count(col):
    out = {}
    for r in rows:
        out[r[col]] = out.get(r[col], 0) + 1
    return out


print("1. Table 1 (paper) vs the workbook, counts of the 208 respondents")
T1 = {"Country": {"Saudi Arabia": 81, "UAE": 58, "Oman": 39, "Qatar": 30},
      "Sector": {"Tourism": 45, "Healthcare": 53, "University": 110},
      "Gender": {"Female": 95, "Male": 113},
      "Role": {"Manager": 83, "Employee": 125}}
for col, tab in T1.items():
    got = count(col)
    print(f"   {col}: " + "; ".join(f"{k} table {v} / workbook {got[k]}" for k, v in tab.items()))
print("   Sector matches Table 1 exactly; Country, Gender and Role do not.")
print("   Text of 3.1: Saudi Arabia 39%, UAE 28%, Oman 19%, Qatar 14%; workbook: "
      + ", ".join(f"{k} {100*v/N:.0f}%" for k, v in count("Country").items()))

print("\n2. 'International Experience High 141 (67.8%) / Low/None 67' (Table 1): IE >= t in the workbook")
ie = X["IE"]
hits = [t for t in np.arange(1.0, 7.01, 0.01) if int((ie >= round(t, 2)).sum()) == 141]
print("   counts at t=4, 4.5, 5, 5.5: " + ", ".join(f"{int((ie >= t).sum())}" for t in (4, 4.5, 5, 5.5)))
print(f"   thresholds t (0.01 steps, 1..7) giving exactly 141: {[round(float(t), 2) for t in hits] or 'none'}; the paper names no such cut-off")

print("\n3. Mean Likert scores: text says 'average Likert scores ranging from 4.6 to 5.2'")
means = {c: X[c].mean() for c in SC}
print("   workbook means: " + ", ".join(f"{c} {m:.2f}" for c, m in means.items()))
print(f"   range {min(means.values()):.2f} to {max(means.values()):.2f}")

print("\n4. Table 2, necessary conditions for high EWA, recomputed with the stated anchors 2 / 4 / 6")


def calib(x, lo=2.0, mid=4.0, hi=6.0):          # Ragin's direct method: 0.05 / 0.5 / 0.95
    k = np.log(0.95 / 0.05)
    dev = x - mid
    return 1 / (1 + np.exp(-np.where(dev < 0, dev * k / (mid - lo), dev * k / (hi - mid))))


F = {c: calib(X[c]) for c in SC}
T2 = {"METACOG": (0.86, 0.71), "COG": (0.83, 0.65), "MOT": (0.84, 0.68), "BEH": (0.88, 0.70),
      "POS": (0.87, 0.74), "IE": (0.79, 0.68), "LP": (0.83, 0.69), "TRN": (0.85, 0.72)}
y = F["EWA"]
for c, (pc, pv) in T2.items():
    m = np.minimum(F[c], y).sum()
    print(f"   {c}: consistency table {pc:.2f} / data {m/y.sum():.2f}; coverage table {pv:.2f} / data {m/F[c].sum():.2f}")
print("   (TRN is read as the workbook's counterpart of 'Training (Digital-Cultural)'; the paper's DCT has no column.)")

print("\n5. Correlations among the nine score columns")
R = np.corrcoef(np.vstack([X[c] for c in SC]))
off = R[np.triu_indices(9, 1)]
print(f"   36 pairwise r: min {off.min():.3f}, max {off.max():.3f}, mean {off.mean():.3f}; |r| > 0.15 in {(abs(off) > 0.15).sum()} pairs")

print("\n6. Bounds and rounding")
allv = np.concatenate([X[c] for c in SC])
print(f"   {allv.size} scores: min {allv.min()}, max {allv.max()}; {(allv == 7).sum()} equal 7.0, {(allv == 1).sum()} equal 1.0")
print("   per column at 7.0: " + ", ".join(f"{c} {(X[c] == 7).sum()}" for c in SC))
frac = np.array([abs(v * 100 - round(v * 100)) < 1e-6 for v in allv]).all()
print(f"   every score has at most 2 decimals: {frac}; integer-valued scores: {(allv == np.round(allv)).sum()}, of which {(allv == 7).sum()} are 7.0 and {((allv == np.round(allv)) & (allv != 7)).sum()} are other integers (chance level for 2-decimal values: about {0.01*(allv != 7).sum():.0f})")
from math import erf, sqrt
p7 = 0.5 * (1 - erf((7.005 - 4.8) / 1.2 / sqrt(2)))
print(f"   P(N(4.8, 1.2) draw > 7.005, i.e. held at 7.0) = {p7:.4f}; expected {p7*allv.size:.1f} held at 7.0 among {allv.size} (observed {(allv == 7).sum()} at 7.0; replay.py: 67 held)")
print(f"   scores: mean {allv.mean():.3f}, SD {allv.std(ddof=1):.3f} (generator parameters 4.8 and 1.2)")

print("\n7. Sector layout")
s = [r["Sector"] for r in rows]
runs = [(s[0], 1)] + [(s[i], i + 1) for i in range(1, N) if s[i] != s[i - 1]]
print(f"   Sector changes only at sheet rows: {[(k, v + 1) for k, v in runs]}")

print("\n8. Probabilities of the Gender and Role draws (seed 42, same order as replay.py)")
rs = np.random.RandomState(42)
rs.choice(4, N)
u = rs.random_sample(2 * N)
for name, u_, lab, pp, note in (("Gender", u[:N], "Female", "0.45", "Table 1 prints 45.7% female"),
                                ("Role", u[N:], "Manager", "0.40", "the text of 3.1 says 40% managers")):
    a = np.array([r[name] == lab for r in rows])
    print(f"   {name}: {lab} cells have uniform draws <= {u_[a].max():.4f}, the others >= {u_[~a].min():.4f}; "
          f"any p({lab}) in that interval gives the same cells (replay.py uses {pp}; {note})")

print("\n9. Robustness claim: Spearman correlation between calibrations 2/4/6 and 95/50/5 percentile anchors")
for c in SC:
    p = np.percentile(X[c], [5, 50, 95])
    print(f"   {c}: rho = {spearmanr(calib(X[c], *p), F[c])[0]:.4f}")
print("   Both calibrations are monotone transforms of the same score, so rho is near 1 whatever the data are.")
