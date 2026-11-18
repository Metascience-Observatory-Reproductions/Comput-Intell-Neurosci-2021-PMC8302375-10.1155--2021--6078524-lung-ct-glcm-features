# Reproducing data in "Lung Cancer Diagnosis Based on an ANN Optimized by Improved TEO Algorithm" with a random number generator

## Summary

- **178 of the 180 values in Table 4**, nine GLCM texture features for the paper's "20 first
  images" of a lung CT database, equal MATLAB's default random stream (`rng('default')`, seed
  5489), rounded to three decimals.
- Each column is `a + b*rand(20,1)` with a round lower bound and width (for example
  Homogeneity is `-0.94 + 0.06*rand`), drawn in one run in the table's column order, left to
  right, after 1,300 earlier draws.
- The paper presents Table 4 as "the GLCM data results of 20 first images from the Lung
  CT-Diagnosis database" and does not say that any values were simulated or randomly generated.
- The Homogeneity column is negative in all 20 rows, while the paper defines homogeneity (its
  Eq. (10)) as a sum of non-negative terms and Table 6 reports it between 0.9907 and 1.0001 for
  the same images.
- Two cells (Sum variance, images 6 and 19) do not reproduce. Tables 5 and 6 are not reproduced
  by any indexed generator.

## Paper

Rong Shan, Tahereh Rezaei. "Lung Cancer Diagnosis Based on an ANN Optimized by Improved TEO
Algorithm." *Computational Intelligence and Neuroscience* 2021, Article ID 6078524.
[doi:10.1155/2021/6078524](https://doi.org/10.1155/2021/6078524) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC8302375). Received 24 May 2021, revised 22 June
2021, accepted 9 July 2021, published 16 July 2021.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

The paper proposes a lung-cancer diagnosis pipeline: normalisation and mean filtering, Kapur
thresholding, extraction of GLCM (grey-level co-occurrence matrix) texture features, feature
selection by an "Improved Thermal Exchange Optimization" (ITEO) algorithm, and a neural-network
classifier tuned by ITEO.

- **Table 4** (caption: "The GLCM data results of 20 first images from the lung CT-diagnosis
  database.") has an "Image #" column (1–20) and nine features: Homogeneity, IMC 1, IMC 2,
  Inverse difference, Highest probability, Sum average, Sum entropy, Sum of square variance and
  Sum variance. Table 5 has the same caption and ten further features; Table 6 ("The optimum
  features using the proposed ITEO applied to GLCM.") repeats seven features for the same 20
  images with a Yes/No class.
- **What the text says** (section 8.2, Simulation Results): "Table 4 indicates the GLCM data
  results of 20 first images from the Lung CT-Diagnosis database." It continues: "As can be
  observed from Table 4, nineteen numbers of GLCM features are employed for the feature
  extraction (Table 5)." The abstract says "19 GLCM features are extracted from the segmented
  images for the final evaluations."
- **Data and software** (section 8.1): the database "contains several images in Dicom format,
  employed from capturing 61 patients", and "The method has been simulated based on MATLAB
  2017b environment". The paper uses "simulated" for running its method on the database.
- **Data Availability**: "The data that support the findings will be available in the Lung
  CT-Diagnosis database of lung cancer images at https://doi.org/10.7937/K9/TCIA.2015.A6V7JI".
- The only random numbers the paper describes are inside the optimiser: in Eq. (20), "rand
  describes a random vector with components in the range [0,1]". No sentence describes the
  feature values in Tables 4–6 as simulated, random or illustrative.

## Finding

All nine columns of Table 4 come from one run of MATLAB's default stream, drawn in the table's
column order:

```matlab
rng('default')                                 % MATLAB's startup state: Mersenne Twister, seed 5489
rand(1300,1);                                  % 1,300 earlier draws (use unknown)
Homogeneity         = -0.94  + 0.06 *rand(20,1);
rand(5,1);                                     % 5 draws (use unknown)
IMC1                = -0.94  + 0.09 *rand(20,1);
IMC2                =  0.2   + 0.63 *rand(20,1);
InverseDifference   =  0.991 + 0.007*rand(20,1);
HighestProbability  =  0.5   + 0.441*rand(20,1);
SumAverage          =  2.1   + 0.6  *rand(20,1);
SumEntropy          =  0.17  + 0.55 *rand(20,1);
SumOfSquareVariance =  0.11  + 0.66 *rand(20,1);
SumVariance         =  0.02  + 0.7  *rand(20,1);
% Table 4 = these columns rounded to 3 decimals
```

- **Distributions.** Every column is uniform on an interval with round ends: Homogeneity on
  [−0.94, −0.88], IMC 1 on [−0.94, −0.85], Inverse difference on [0.991, 0.998], Sum average on
  [2.1, 2.7], and so on (`checks.py`, observation 1). Rounding the generated values to three
  decimals gives the printed digits; 13 printed cells drop trailing zeros (for example −0.88
  for −0.880).
- **Stream positions.** Homogeneity is draws 1300–1319. The other eight columns follow without
  a gap, 20 draws each, from draw 1325 to draw 1484, in the order the table prints them.
- **Derived columns.** None: each column is its own block of draws.
- **Beyond the screen.** The automated screen matched eight columns (153 cells). This
  reproduction adds the Inverse difference column (draws 1365–1384, 20 cells), which fills the
  gap between IMC 2 and Highest probability, and Sum variance for images 1–5 (draws 1465–1469).
- **Not reproduced.** Sum variance for image 6 (printed 0.075; the stream gives 0.375) and
  image 19 (printed 0.068; the stream gives 0.608).
- The paper does not say that the values were simulated.

`python replay.py` (NumPy) and `octave --no-gui --quiet replay.m` (MATLAB or GNU Octave) seed
once, draw in this order and compare every cell; `replay.py` writes `compare.csv` and ends with:

```
178 of 178 claimed Table 4 cells reproduced at the printed precision.
```

## Published vs generated values

Table 4, five of its nine columns, with the paper's column names. "Published" is the value as
printed; "generated" is the recipe's output rounded to three decimals. The two cells that do
not reproduce are in bold. `compare.csv` has all nine columns, the unrounded generated values
and the differences.

<table>
  <thead>
    <tr>
      <th rowspan="2">Image #</th>
      <th colspan="2">Homogeneity</th>
      <th colspan="2">IMC 2</th>
      <th colspan="2">Inverse difference</th>
      <th colspan="2">Highest probability</th>
      <th colspan="2">Sum variance</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td align="right">−0.916</td><td align="right">−0.916</td><td align="right">0.654</td><td align="right">0.654</td><td align="right">0.997</td><td align="right">0.997</td><td align="right">0.717</td><td align="right">0.717</td><td align="right">0.662</td><td align="right">0.662</td></tr>
    <tr><td align="center">2</td><td align="right">−0.900</td><td align="right">−0.900</td><td align="right">0.212</td><td align="right">0.212</td><td align="right">0.992</td><td align="right">0.992</td><td align="right">0.531</td><td align="right">0.531</td><td align="right">0.711</td><td align="right">0.711</td></tr>
    <tr><td align="center">3</td><td align="right">−0.884</td><td align="right">−0.884</td><td align="right">0.625</td><td align="right">0.625</td><td align="right">0.991</td><td align="right">0.991</td><td align="right">0.891</td><td align="right">0.891</td><td align="right">0.374</td><td align="right">0.374</td></tr>
    <tr><td align="center">4</td><td align="right">−0.891</td><td align="right">−0.891</td><td align="right">0.476</td><td align="right">0.476</td><td align="right">0.992</td><td align="right">0.992</td><td align="right">0.529</td><td align="right">0.529</td><td align="right">0.21</td><td align="right">0.210</td></tr>
    <tr><td align="center">5</td><td align="right">−0.911</td><td align="right">−0.911</td><td align="right">0.476</td><td align="right">0.476</td><td align="right">0.992</td><td align="right">0.992</td><td align="right">0.692</td><td align="right">0.692</td><td align="right">0.091</td><td align="right">0.091</td></tr>
    <tr><td align="center">6</td><td align="right">−0.895</td><td align="right">−0.895</td><td align="right">0.274</td><td align="right">0.274</td><td align="right">0.993</td><td align="right">0.993</td><td align="right">0.865</td><td align="right">0.865</td><td align="right"><b>0.075</b></td><td align="right"><b>0.375</b></td></tr>
    <tr><td align="center">7</td><td align="right">−0.915</td><td align="right">−0.915</td><td align="right">0.713</td><td align="right">0.713</td><td align="right">0.993</td><td align="right">0.993</td><td align="right">0.674</td><td align="right">0.674</td><td align="right">0.43</td><td align="right">0.430</td></tr>
    <tr><td align="center">8</td><td align="right">−0.882</td><td align="right">−0.882</td><td align="right">0.405</td><td align="right">0.405</td><td align="right">0.991</td><td align="right">0.991</td><td align="right">0.771</td><td align="right">0.771</td><td align="right">0.554</td><td align="right">0.554</td></tr>
    <tr><td align="center">9</td><td align="right">−0.881</td><td align="right">−0.881</td><td align="right">0.355</td><td align="right">0.355</td><td align="right">0.995</td><td align="right">0.995</td><td align="right">0.861</td><td align="right">0.861</td><td align="right">0.078</td><td align="right">0.078</td></tr>
    <tr><td align="center">10</td><td align="right">−0.888</td><td align="right">−0.888</td><td align="right">0.416</td><td align="right">0.416</td><td align="right">0.992</td><td align="right">0.992</td><td align="right">0.891</td><td align="right">0.891</td><td align="right">0.483</td><td align="right">0.483</td></tr>
    <tr><td align="center">11</td><td align="right">−0.917</td><td align="right">−0.917</td><td align="right">0.437</td><td align="right">0.437</td><td align="right">0.992</td><td align="right">0.992</td><td align="right">0.911</td><td align="right">0.911</td><td align="right">0.382</td><td align="right">0.382</td></tr>
    <tr><td align="center">12</td><td align="right">−0.913</td><td align="right">−0.913</td><td align="right">0.544</td><td align="right">0.544</td><td align="right">0.995</td><td align="right">0.995</td><td align="right">0.584</td><td align="right">0.584</td><td align="right">0.14</td><td align="right">0.140</td></tr>
    <tr><td align="center">13</td><td align="right">−0.925</td><td align="right">−0.925</td><td align="right">0.554</td><td align="right">0.554</td><td align="right">0.997</td><td align="right">0.997</td><td align="right">0.614</td><td align="right">0.614</td><td align="right">0.677</td><td align="right">0.677</td></tr>
    <tr><td align="center">14</td><td align="right">−0.893</td><td align="right">−0.893</td><td align="right">0.449</td><td align="right">0.449</td><td align="right">0.998</td><td align="right">0.998</td><td align="right">0.896</td><td align="right">0.896</td><td align="right">0.433</td><td align="right">0.433</td></tr>
    <tr><td align="center">15</td><td align="right">−0.887</td><td align="right">−0.887</td><td align="right">0.451</td><td align="right">0.451</td><td align="right">0.995</td><td align="right">0.995</td><td align="right">0.762</td><td align="right">0.762</td><td align="right">0.328</td><td align="right">0.328</td></tr>
    <tr><td align="center">16</td><td align="right">−0.885</td><td align="right">−0.885</td><td align="right">0.525</td><td align="right">0.525</td><td align="right">0.998</td><td align="right">0.998</td><td align="right">0.722</td><td align="right">0.722</td><td align="right">0.679</td><td align="right">0.679</td></tr>
    <tr><td align="center">17</td><td align="right">−0.907</td><td align="right">−0.907</td><td align="right">0.614</td><td align="right">0.614</td><td align="right">0.995</td><td align="right">0.995</td><td align="right">0.77</td><td align="right">0.770</td><td align="right">0.479</td><td align="right">0.479</td></tr>
    <tr><td align="center">18</td><td align="right">−0.904</td><td align="right">−0.904</td><td align="right">0.799</td><td align="right">0.799</td><td align="right">0.995</td><td align="right">0.995</td><td align="right">0.861</td><td align="right">0.861</td><td align="right">0.336</td><td align="right">0.336</td></tr>
    <tr><td align="center">19</td><td align="right">−0.931</td><td align="right">−0.931</td><td align="right">0.655</td><td align="right">0.655</td><td align="right">0.993</td><td align="right">0.993</td><td align="right">0.735</td><td align="right">0.735</td><td align="right"><b>0.068</b></td><td align="right"><b>0.608</b></td></tr>
    <tr><td align="center">20</td><td align="right">−0.886</td><td align="right">−0.886</td><td align="right">0.452</td><td align="right">0.452</td><td align="right">0.994</td><td align="right">0.994</td><td align="right">0.589</td><td align="right">0.589</td><td align="right">0.393</td><td align="right">0.393</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **Ranges.** All 20 values of each column lie inside the recipe's interval; for instance
   Inverse difference runs from 0.991 to 0.998 and Sum average from 2.194 to 2.680.
2. **Sign of Homogeneity.** Table 4 reports Homogeneity between −0.931 and −0.881 (20 of 20
   negative). The paper's Eq. (10) defines it as a sum of f(i,j)/(1+(i−j)²) terms, which cannot be
   negative when f is a co-occurrence frequency, and Table 6 gives 0.9907 to 1.0001 for the
   same 20 images.
3. **Homogeneity and Inverse difference.** In Table 6 these two features differ by at most
   0.0021 (median 0.0001; correlation 0.945). In Table 4 their correlation is −0.112.
4. **Table 4 vs Table 6.** Four feature names appear in both tables for the same image numbers.
   Homogeneity, Highest probability and Sum average agree to three decimals in 0 of 20 rows
   (largest differences 1.9311, 0.3511 and 0.6272); Inverse difference in 3 of 20.
5. **Table 5 vs Table 6.** Energy is identical in 14 of 20 rows (it differs for images 6, 7, 12,
   13, 17 and 18).
6. **Feature count.** Tables 4 and 5 have 9 + 10 = 19 feature columns, the "nineteen" features
   the text describes.

## Not explained

- **Sum variance, images 6 and 19.** The printed 0.075 and 0.068 are not the stream values at
  those positions (0.375 and 0.608). They may have been edited after generation, or come from
  another source.
- **Tables 5 and 6.** `rngdetect screen` (24 generator families × 1,104 seeds, ordered and
  order-free matching) finds no match in any column of either table; the saved outputs are in
  `screen/`. Their columns are related to each other (observations 3 and 5).
- **The 1,300 draws before Table 4, and the 5 draws after Homogeneity.** What they were used
  for is unknown. They may be other calculations run in the same MATLAB session, including the
  optimiser's own random draws.

## Open checks

- Compute GLCM features for the first 20 images of the Lung CT-Diagnosis collection
  (doi:10.7937/K9/TCIA.2015.A6V7JI) and compare them with Tables 4–6.
- The paper reports a best cost of 0.75 and 92.27% accuracy, 96.4% sensitivity and 97.61%
  specificity. None of these can be recomputed from the published tables.
- A web search found no earlier version (thesis, preprint or conference paper) of this work.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why
  the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 4, column 'Homogeneity' | `np.random.seed(5489)`, then `-0.94 + 0.06 * np.random.random_sample(1320)` | `rng('default')`, then `-0.94 + 0.06 * rand(1320, 1)` | 1300–1319 | 20 of 20 |
| F1B2 | Table 4, column 'IMC 1' | `np.random.seed(5489)`, then `-0.94 + 0.09 * np.random.random_sample(1345)` | `rng('default')`, then `-0.94 + 0.09 * rand(1345, 1)` | 1325–1344 | 20 of 20 |
| F1B3 | Table 4, column 'IMC 2' | `np.random.seed(5489)`, then `0.2 + 0.63 * np.random.random_sample(1365)` | `rng('default')`, then `0.2 + 0.63 * rand(1365, 1)` | 1345–1364 | 20 of 20 |
| F1B4 | Table 4, column 'Highest probability' | `np.random.seed(5489)`, then `0.5 + 0.441 * np.random.random_sample(1405)` | `rng('default')`, then `0.5 + 0.441 * rand(1405, 1)` | 1385–1404 | 20 of 20 |
| F1B5 | Table 4, column 'Sum average' | `np.random.seed(5489)`, then `2.1 + 0.6 * np.random.random_sample(1425)` | `rng('default')`, then `2.1 + 0.6 * rand(1425, 1)` | 1405–1424 | 20 of 20 |
| F1B6 | Table 4, column 'Sum entropy' | `np.random.seed(5489)`, then `0.17 + 0.55 * np.random.random_sample(1445)` | `rng('default')`, then `0.17 + 0.55 * rand(1445, 1)` | 1425–1444 | 20 of 20 |
| F1B7 | Table 4, column 'Sum of square variance' | `np.random.seed(5489)`, then `0.11 + 0.66 * np.random.random_sample(1465)` | `rng('default')`, then `0.11 + 0.66 * rand(1465, 1)` | 1445–1464 | 20 of 20 |
| F1B8 | Table 4, column 'Sum variance' | `np.random.seed(5489)`, then `0.02 + 0.7 * np.random.random_sample(1485)` | `rng('default')`, then `0.02 + 0.7 * rand(1485, 1)` | 1471–1484 | 13 of 13 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `table4_glcm_features.csv` | Table 4 as published (Image # and nine features), transcribed from the article XML |
| `table5_glcm_features.csv`, `table6_optimum_features.csv` | Tables 5 and 6 as published, used by `checks.py` and screened |
| `replay.py` | regenerates Table 4 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave (Octave loads the MT19937 state) |
| `checks.py` | consistency checks that need no generator |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), per cell |
| `screen/` | `rngdetect screen` output for Tables 5 and 6 (no matches) |
| `sources/` | downloaded material for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated.** None in the article.
