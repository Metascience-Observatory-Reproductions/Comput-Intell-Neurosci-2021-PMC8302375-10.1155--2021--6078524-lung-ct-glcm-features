"""Consistency checks on Tables 4, 5 and 6 of Shan & Rezaei (2021) that need no generator.

All three tables report GLCM texture features for the same "20 first images" of the Lung
CT-Diagnosis database (Tables 4 and 5: "The GLCM data results of 20 first images from the lung
CT-diagnosis database."; Table 6: "The optimum features using the proposed ITEO applied to GLCM.").
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name):
    rows = list(csv.DictReader(open(HERE / name, encoding="utf-8")))
    return rows, {k: np.array([float(r[k]) for r in rows]) for k in rows[0]
                  if k not in ("Image #", "Class")}


t4_rows, t4 = load("table4_glcm_features.csv")
_, t5 = load("table5_glcm_features.csv")
_, t6 = load("table6_optimum_features.csv")

RECIPE = {  # interval [a, a + b) of each Table 4 column under the replay.py recipe
    "Homogeneity": (-0.94, -0.88), "IMC 1": (-0.94, -0.85), "IMC 2": (0.2, 0.83),
    "Inverse difference": (0.991, 0.998), "Highest probability": (0.5, 0.941),
    "Sum average": (2.1, 2.7), "Sum entropy": (0.17, 0.72),
    "Sum of square variance": (0.11, 0.77), "Sum variance": (0.02, 0.72),
}

print("1. Ranges of the Table 4 columns and the recipe's interval [a, a + b]:")
for k, (lo, hi) in RECIPE.items():
    v = t4[k]
    inside = int(np.sum((v >= lo - 0.0005) & (v <= hi + 0.0005)))
    print(f"   {k:24s} min {v.min():7.3f}  max {v.max():7.3f}  interval [{lo:g}, {hi:g}]"
          f"  {inside} of {len(v)} inside")

print("2. Homogeneity is negative in Table 4 but positive in Table 6:")
print(f"   Table 4: {int(np.sum(t4['Homogeneity'] < 0))} of 20 negative "
      f"({t4['Homogeneity'].min():.3f} to {t4['Homogeneity'].max():.3f}).")
print(f"   Table 6, same images: {int(np.sum(t6['Homogeneity'] > 0))} of 20 positive "
      f"({t6['Homogeneity'].min():.4f} to {t6['Homogeneity'].max():.4f}).")
print("   The paper's Eq. (10) defines homogeneity as a sum of f(i,j) / (1 + (i - j)^2) terms.")

d6 = t6["Homogeneity"] - t6["Inverse difference"]
r4 = np.corrcoef(t4["Homogeneity"], t4["Inverse difference"])[0, 1]
r6 = np.corrcoef(t6["Homogeneity"], t6["Inverse difference"])[0, 1]
print("3. Homogeneity vs Inverse difference:")
print(f"   Table 6: differ by at most {np.abs(d6).max():.4f} (median {np.median(np.abs(d6)):.4f}); "
      f"correlation {r6:.3f}.")
print(f"   Table 4: correlation {r4:.3f}.")

print("4. Table 4 vs Table 6, same feature names, same image numbers:")
for k in ("Homogeneity", "Inverse difference", "Highest probability", "Sum average"):
    a, b = t4[k], np.round(t6[k], 3)
    print(f"   {k:20s} equal at 3 decimals in {int(np.sum(a == b))} of 20 rows; "
          f"largest difference {np.abs(t4[k] - t6[k]).max():.4f}")

eq = t5["Energy"] == t6["Energy"]
print("5. Table 5 vs Table 6 'Energy': identical in "
      f"{int(eq.sum())} of 20 rows; differing rows {[int(r['Image #']) for r, e in zip(t4_rows, eq) if not e]}.")

n_feat = (len(t4) + len(t5))
print(f"6. Tables 4 and 5 together have {len(t4)} + {len(t5)} = {n_feat} feature columns "
      "(the text: 'nineteen numbers of GLCM features are employed').")

short = [(int(r["Image #"]), k, r[k]) for r in t4_rows for k in RECIPE
         if len(r[k].split(".")[1]) < 3]
padded = [(int(r["Image #"]), k, r[k]) for r in t4_rows for k in RECIPE
          if r[k].endswith("0") and len(r[k].split(".")[1]) == 3]
print(f"7. Table 4 printing: {len(short)} of 180 cells have fewer than 3 decimals "
      f"(trailing zeros dropped, e.g. {short[0][2]} for image {short[0][0]}, {short[0][1]}); "
      f"{len(padded)} printed with a trailing zero ({', '.join(f'{v} image {i}' for i, _, v in padded)}).")
