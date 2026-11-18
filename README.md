# Reproducing data in "Digital cultural intelligence and its role in enhancing expatriate work adjustment: A configurational approach in global work environments" with a random number generator

**Summary**

- The S2 File of the paper (`pone.0342645.s002.xlsx`, sheet `Sheet1`, 208 rows) is reproduced cell by cell by one seeded NumPy stream (legacy `RandomState`, seed 42): **2,496 of 2,496** generated cells. These are the nine score columns (METACOG, COG, MOT, BEH, POS, IE, LP, TRN, EWA; 1,872 cells) plus Country, Gender and Role (624 cells).
- The recipe is `normal(4.8, 1.2, 208)` per score column, rounded to 2 decimals and held at the Likert bound 7.0. Country, Gender and Role are `np.random.choice` draws made first from the same stream. The fourth label column, Sector, takes no draws: it is three fixed blocks.
- The paper presents the 208 rows as "completed surveys from practitioners in four GCC states", collected with an online questionnaire in October 2025. It does not say any value was generated.
- The paper's Table 1 agrees with the workbook for Sector only. Its Country, Gender and Role counts differ from the workbook, and the necessary-condition values of Table 2 are not recovered from the workbook scores (see *Supporting observations*).

## Paper

Mahdy F., Binzafrah F., Elsawy O. "Digital cultural intelligence and its role in enhancing expatriate work adjustment: A configurational approach in global work environments." *PLOS One* 2026; 21(2): e0342645.
[doi:10.1371/journal.pone.0342645](https://doi.org/10.1371/journal.pone.0342645) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12904368).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The Supporting Information lists "S2 File fsQCA.(XLSX)". The workbook has one sheet with 208 respondent rows and 13 columns: Sector, Country, Gender, Role and nine scores. The paper's analysis uses fuzzy-set qualitative comparative analysis (fsQCA) on a "seven-point Likert scale".

What the paper says about the data:

- Section 3.1 (Sample description): "The final sample comprised 208 completed surveys from practitioners in four GCC states".
- Section 3.2: "the present study is based on systematically collected survey data rather than interviews or narrative accounts".
- Section 3.4 (Ethical statement): "The online questionnaire was distributed electronically, and informed consent was implied through the participants’ voluntary completion and submission of the survey form." and "The data collection period began on 07/10/2025 and concluded on 16/10/2025."
- Data Availability: "All relevant data are within the manuscript and its Supporting Information files."
- Section 4.1: "Three thresholds were set at 2.0 (outer limit of non-membership), 4.0 (crossover point), and 6.0 (full membership)."

No sentence in the Methods, the captions or the data availability statement mentions simulated, generated or synthetic values. The only uses of "simulate" are in the managerial recommendations (training "digital simulations").

`PLOS-One-2026-PMC12904368-10.1371--journal.pone.0342645-expatriate-survey-scores.csv` is the sheet transcribed with its own column names, plus a `Row` column (the sheet row).

## Finding

The whole sheet is reproduced by this program (Python/NumPy; legacy seeding):

```python
import numpy as np

rs = np.random.RandomState(42)                       # = np.random.seed(42)
country = rs.choice(["Saudi Arabia", "UAE", "Oman", "Qatar"], 208)
gender  = rs.choice(["Female", "Male"], 208, p=[0.45, 0.55])
role    = rs.choice(["Manager", "Employee"], 208, p=[0.40, 0.60])
for col in ["METACOG", "COG", "MOT", "BEH", "POS", "IE", "LP", "TRN", "EWA"]:   # sheet order
    x = rs.normal(4.8, 1.2, 208)
    score = np.clip(np.round(x, 2), 1, 7)            # published value
sector = ["Tourism"] * 45 + ["Healthcare"] * 53 + ["University"] * 110          # no draws
```

- **Scores: 1,872 of 1,872 cells.** Every score column is one block of 208 consecutive normal draws with mean 4.8 and SD 1.2, in the order of the sheet's columns. Published values equal the draw rounded to 2 decimals. No draw is below 1; **67** draws exceed 7 and are published as exactly 7.0 (the "held_at_bound" column of `compare.csv` lists them).
- **Country, Gender, Role: 624 of 624 cells.** These are the first draws of the stream, one block after another. Country is drawn with equal probabilities. For Gender and Role the data fix only an interval for the probability; 0.45 (Female) and 0.40 (Manager) lie inside it and are the values `replay.py` uses. The text of 3.1 gives "40% of the sample were managers".
- **Sector** is Tourism in sheet rows 2–46, Healthcare in rows 47–99 and University in rows 100–209, with counts 45, 53 and 110, equal to Table 1. It uses no draws, so it is not counted among the reproduced cells.
- **One program.** The score blocks continue directly after the three categorical draws, so the sheet is one stream drawn in the column order Country, Gender, Role, then the nine scores. (Technical notes explain why the first score block appears at normal-stream position 396.)
- **No derived columns.** The workbook has no calculated column.
- The paper does not say the values were simulated, and states that the 208 rows are survey responses.

`python replay.py` (NumPy only) regenerates every cell, writes `compare.csv` and exits non-zero on any mismatch. Its last line:

    2496 of 2496 generated cells reproduced (Country, Gender, Role and nine score columns).

## Published vs generated values

First two and last respondent rows (sheet rows 2, 3 and 209), generated values rounded as printed; `compare.csv` has all 208 rows with the unrounded draws and every column. Row 3's COG and POS are draws above 7 published as 7.

<table>
<tr><th>Sheet row</th><th></th><th>Country</th><th>Gender</th><th>Role</th><th>METACOG</th><th>COG</th><th>MOT</th><th>BEH</th><th>POS</th><th>IE</th><th>LP</th></tr>
<tr><td rowspan="2">2</td><td>published</td><td>Oman</td><td>Male</td><td>Manager</td><td>2.74</td><td>5.3</td><td>6.54</td><td>5.43</td><td>5.96</td><td>4.5</td><td>3.53</td></tr>
<tr><td>generated</td><td>Oman</td><td>Male</td><td>Manager</td><td>2.74</td><td>5.3</td><td>6.54</td><td>5.43</td><td>5.96</td><td>4.5</td><td>3.53</td></tr>
<tr><td rowspan="2">3</td><td>published</td><td>Qatar</td><td>Female</td><td>Employee</td><td>6.42</td><td>7</td><td>5.04</td><td>4.11</td><td>7</td><td>6.73</td><td>5.31</td></tr>
<tr><td>generated</td><td>Qatar</td><td>Female</td><td>Employee</td><td>6.42</td><td>7</td><td>5.04</td><td>4.11</td><td>7</td><td>6.73</td><td>5.31</td></tr>
<tr><td rowspan="2">209</td><td>published</td><td>Qatar</td><td>Female</td><td>Manager</td><td>6.43</td><td>4.27</td><td>5.31</td><td>4.62</td><td>5.14</td><td>5.34</td><td>6.93</td></tr>
<tr><td>generated</td><td>Qatar</td><td>Female</td><td>Manager</td><td>6.43</td><td>4.27</td><td>5.31</td><td>4.62</td><td>5.14</td><td>5.34</td><td>6.93</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Table 1 matches the workbook for Sector only.**
   - Country, Table 1 / workbook: Saudi Arabia 81 / 48, UAE 58 / 46, Oman 39 / 56, Qatar 30 / 58. The text of 3.1 gives 39%, 28%, 19% and 14%; the workbook has 23%, 22%, 27% and 28%.
   - Gender: female 95 / 90, male 113 / 118. Role: manager 83 / 80, employee 125 / 128.
   - Sector: 45 / 53 / 110 in both.
2. **"International Experience High 141" is not recovered.** With IE >= 4 the workbook has 160 high cases, with IE >= 5 it has 95; only cut-offs of 4.27–4.28 give 141, and the paper names none.
3. **Mean scores.** The text of 3.1 gives "average Likert scores ranging from 4.6 to 5.2". The nine workbook means run from 4.70 (METACOG) to 4.99 (MOT).
4. **Table 2 is not recovered from the workbook.** With the stated anchors 2.0 / 4.0 / 6.0 and Ragin's direct method, necessity consistency for high EWA is 0.77–0.82 across the eight conditions (Table 2: 0.79–0.88), and coverage 0.77–0.79 (Table 2: 0.65–0.74). Treating TRN as the "Training" condition is an assumption, and the calibration formula is the standard one, not one the paper spells out. The text speaks of "ten conditions" while Table 2 lists eight.
5. **The score columns are uncorrelated.** The 36 pairwise correlations among the nine scores lie between -0.19 and 0.13 (mean -0.008). The scores are presented as dimensions of one construct and its outcome, which would ordinarily correlate positively.
6. **Bounds and rounding.** 1,872 scores, mean 4.829, SD 1.160; minimum 1.18, maximum 7.0. 67 equal 7.0 and none equals 1.0, against about 62 expected for draws of N(4.8, 1.2) above 7. All values have at most 2 decimals.
7. **The robustness check cannot fail.** The text reports a Spearman correlation above 0.95 between the 2/4/6 calibration and 95/50/5 percentile anchors. Both calibrations are monotone transforms of one score; `checks.py` finds rho = 1.0000 for all nine columns.

## Not explained

- **Why the values are in the workbook.** The match shows equality with a generator's output, not how the values entered the paper.
- **Table 1's Country, Gender, Role and International Experience counts**, which do not follow from the S2 workbook, and **Table 2's values** (observations 1, 2 and 4). Table 1 might describe a different version of the dataset; nothing in the repository can show that.
- **The configurations of Tables 3 and 4** are not recomputed: the workbook has no DCT column, and the truth-table analysis was not rerun.
- **Gender and Role probabilities.** Any value inside the stated interval reproduces the cells; the exact probabilities are not determined.

## Open checks

- Run the fsQCA truth-table analysis (frequency cutoff 5, consistency cutoff 0.80) on the workbook and compare Tables 3 and 4.
- Compare the S3 File questionnaire (item count, response format) with the 2-decimal scores of the workbook, which are not integer Likert answers.
- Look for other versions of the dataset (a preprint, a thesis or the authors' own data deposit) that match Table 1.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- Legacy NumPy `choice` without `p` takes one 32-bit word per draw, so Country uses words 0–207. `choice` with `p` takes one 53-bit double (two words) per draw, so Gender uses words 208–623 and Role words 624–1039. The score draws start at word 1040.
- Legacy `normal` is the polar method, which accepts about 78.5% of its candidate pairs. In a fresh seed-42 normal stream the first score block therefore starts at normal position 396, and the nine blocks occupy positions 396–2267 (208 draws each). That is why a screen that starts every stream fresh reports "positions 396–2267" without knowing what precedes them.
- The generated kit below counts 1,806 of the 1,872 score cells as "claimed": the screen leaves out cells held at the bound 7.0 and a few it set aside from its own fit. `replay.py` covers all 1,872 and also Country, Gender and Role, which the screen did not report.
- Every score column has an even number of draws, so no cached normal carries over between columns.

## Related reproductions

None: no author of this paper (Mahdy, Binzafrah, Elsawy) appears among the other flagged papers' author lists in the local screen folders.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0342645.s002.xlsx [Sheet1], column 'LP' | `np.random.seed(42)`, then `np.random.normal(4.8, 1.2, 1852)` | — | 1644–1851 | 203 of 203 |
| F1B2 | pone.0342645.s002.xlsx [Sheet1], column 'METACOG' | `np.random.seed(42)`, then `np.random.normal(4.8, 1.2, 604)` | — | 396–603 | 202 of 202 |
| F1B3 | pone.0342645.s002.xlsx [Sheet1], column 'TRN' | `np.random.seed(42)`, then `np.random.normal(4.8, 1.2, 2060)` | — | 1852–2059 | 202 of 202 |
| F1B4 | pone.0342645.s002.xlsx [Sheet1], column 'EWA' | `np.random.seed(42)`, then `np.random.normal(4.8, 1.2, 2268)` | — | 2060–2267 | 202 of 202 |
| F1B5 | pone.0342645.s002.xlsx [Sheet1], column 'COG' | `np.random.seed(42)`, then `np.random.normal(4.8, 1.2, 812)` | — | 604–811 | 201 of 201 |
| F1B6 | pone.0342645.s002.xlsx [Sheet1], column 'POS' | `np.random.seed(42)`, then `np.random.normal(4.8, 1.2, 1436)` | — | 1228–1435 | 200 of 200 |
| F1B7 | pone.0342645.s002.xlsx [Sheet1], column 'MOT' | `np.random.seed(42)`, then `np.random.normal(4.8, 1.2, 1020)` | — | 812–1019 | 199 of 199 |
| F1B8 | pone.0342645.s002.xlsx [Sheet1], column 'BEH' | `np.random.seed(42)`, then `np.random.normal(4.8, 1.2, 1228)` | — | 1020–1227 | 199 of 199 |
| F1B9 | pone.0342645.s002.xlsx [Sheet1], column 'IE' | `np.random.seed(42)`, then `np.random.normal(4.8, 1.2, 1644)` | — | 1436–1643 | 198 of 198 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PLOS-One-2026-PMC12904368-10.1371--journal.pone.0342645-expatriate-survey-scores.csv` | the S2 workbook's Sheet1, transcribed |
| `replay.py` | regenerates all cells with NumPy and compares them; writes `compare.csv` |
| `compare.csv` | published, generated (unrounded draw) and difference for every cell |
| `checks.py` | comparisons of the workbook with the paper's Table 1, Table 2 and text |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | local copies of the S2 workbook and the article XML (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "the Deanship of Research and Graduate Studies at King Khalid University, KSA, for funding this work through .(General Research Project under grant number (GRP/5/46) -2025. The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
