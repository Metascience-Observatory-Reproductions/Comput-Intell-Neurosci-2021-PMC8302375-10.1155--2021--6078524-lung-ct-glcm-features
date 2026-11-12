"""Regenerate Table 4 of Shan & Rezaei (2021), "Lung Cancer Diagnosis Based on an ANN Optimized
by Improved TEO Algorithm", from MATLAB's default random stream, using NumPy only.

MATLAB's rng('default') (or a fresh MATLAB session) is the Mersenne Twister seeded with 5489, and
its rand() doubles are bit-identical to numpy.random.RandomState(5489).random_sample(). The
recipe seeds once and draws in order: 1,300 draws of unknown use, the Homogeneity column, 5 more
draws of unknown use, then the other eight columns of Table 4, 20 draws each, left to right.

Writes compare.csv (published, generated = the generator's exact output, diff = published -
generated) and exits non-zero unless every claimed cell equals the generated value rounded to the
printed precision (three decimals; trailing zeros are dropped in some printed cells).
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# column name in Table 4 -> (lower bound a, width b): value = a + b * rand
COLUMNS = [
    ("Homogeneity", -0.94, 0.06),
    ("IMC 1", -0.94, 0.09),
    ("IMC 2", 0.2, 0.63),
    ("Inverse difference", 0.991, 0.007),
    ("Highest probability", 0.5, 0.441),
    ("Sum average", 2.1, 0.6),
    ("Sum entropy", 0.17, 0.55),
    ("Sum of square variance", 0.11, 0.66),
    ("Sum variance", 0.02, 0.7),
]
SKIP_BEFORE = 1300      # draws 0-1299: not identified
SKIP_AFTER_FIRST = 5    # draws 1320-1324, between Homogeneity and IMC 1: not identified
N = 20                  # images 1-20

# Published cells that the stream does not reproduce (image number, column); listed under
# "Not explained" in the README. They are compared and reported but not claimed.
NOT_CLAIMED = {(6, "Sum variance"), (19, "Sum variance")}

rs = np.random.RandomState(5489)   # MATLAB: rng('default')
rs.random_sample(SKIP_BEFORE)
gen, start = {}, {}
for k, (name, a, b) in enumerate(COLUMNS):
    start[name] = SKIP_BEFORE + k * N + (SKIP_AFTER_FIRST if k else 0)
    gen[name] = a + b * rs.random_sample(N)
    if k == 0:
        rs.random_sample(SKIP_AFTER_FIRST)

rows = list(csv.DictReader(open(HERE / "table4_glcm_features.csv", encoding="utf-8")))
assert len(rows) == N

out, ok, claimed, unclaimed = [], 0, 0, []
per_col = {name: [0, 0] for name, _, _ in COLUMNS}
for i, r in enumerate(rows):
    img = int(r["Image #"])
    rec = {"Image #": img}
    for name, _, _ in COLUMNS:
        text = r[name]
        pub, g = float(text), float(gen[name][i])
        d = pub - g
        rec[f"{name}_published"] = text
        rec[f"{name}_generated"] = repr(g)
        rec[f"{name}_diff"] = "0" if d == 0 else f"{d:.2e}"
        hit = abs(d) <= 0.0005 + 1e-12   # half a unit of the third decimal
        if (img, name) in NOT_CLAIMED:
            unclaimed.append((img, name, text, g, hit))
            continue
        claimed += 1
        per_col[name][1] += 1
        if hit:
            ok += 1
            per_col[name][0] += 1
        else:
            print(f"MISMATCH image {img}, {name}: published {text}, generated {g:.6f}")
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)

for name, a, b in COLUMNS:
    s = start[name]
    print(f"{name:24s} {a:g} + {b:g} * rand, draws {s}-{s + N - 1}: "
          f"{per_col[name][0]} of {per_col[name][1]} claimed cells reproduced")
for img, name, text, g, hit in unclaimed:
    print(f"not claimed: image {img}, {name}: published {text}, stream value {g:.4f}"
          f" ({'reproduced' if hit else 'not reproduced'})")
print(f"{ok} of {claimed} claimed Table 4 cells reproduced at the printed precision.")
sys.exit(0 if ok == claimed else 1)
