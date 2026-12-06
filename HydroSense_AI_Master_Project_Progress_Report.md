# HydroSense AI — Master Project Progress Report

> **Purpose:** Keep one evolving record of project progress, decisions, results, and next steps. Update this file throughout the project, especially at the end of each sprint. Only mark work complete when it has actually been done.

## Project at a glance

| Item | Details |
|---|---|
| Project name | **HydroSense AI** |
| Project title | AI-Based Condition Monitoring and Fault Diagnosis of Industrial Hydraulic Systems |
| Dataset | UCI Condition Monitoring of Hydraulic Systems (CC BY 4.0) |
| Project type | Offline machine-learning experimentation using experimental hydraulic-system sensor data |
| Planned schedule | 22 November–20 December 2026 |
| Sprint structure | 4 sprints (plan corrected on 6 December 2026, see below) |
| Current overall status | Sprint 1 partially complete; Sprints 2–4 not started |
| Last updated | 6 December 2026 |

## Project goal

Develop and evaluate machine-learning models that use hydraulic-system sensor measurements to classify the operating condition of one or more components: the cooler, valve, pump, or accumulator. Compare model performance and investigate which sensor features are useful for diagnosis.

This project uses an experimental test-rig dataset. Results should not be presented as proven performance in an Egyptian factory unless they are validated on relevant factory data. The project classifies component conditions; it does not automatically predict failure time or Remaining Useful Life (RUL).

## Corrected plan (agreed 6 December 2026)

**Golden rule:** anything that *learns* from the data (label-based EDA, cleaning rules, feature selection, scaling, model training) uses the **training set only**. The test set is used **once**, in Sprint 4.

| Sprint | Original dates | Focus (corrected) | Revised schedule (6 Dec) |
|---|---|---|---|
| 1 | 22–28 Nov | Data understanding, structural checks (all data), **stratified train/test split**, EDA on the training set only | Finish fixes 6–8 Dec |
| 2 | 29 Nov–5 Dec | Data cleaning (rules decided from train, applied to both) and per-cycle feature extraction (mean, std, min, max, RMS). **No feature selection here.** | 9–11 Dec |
| 3 | 6–12 Dec | Preprocessing (scaler fit on train only), feature selection (train only), baseline, five algorithms, cross-validation inside the training set | 12–16 Dec |
| 4 | 13–20 Dec | Final evaluation on the test set (once), interpretation, documentation | 17–20 Dec |

Why the plan changed: the original plan did feature selection before the split (Sprint 2) and split later (Sprint 3), which risks data leakage. The split now happens in Sprint 1.

## Progress snapshot

| Sprint | Planned dates | Focus | Status | Completion |
|---|---|---|---|---:|
| Sprint 1 | 22–28 Nov 2026 | Data understanding, split, and EDA | **Partially complete.** Understanding, structural checks, and EDA are done on ALL 2,205 cycles. The train/test split, saved split indices, and the train-only re-run of label-based EDA are pending. | Partial* |
| Sprint 2 | 29 Nov–5 Dec 2026 | Data cleaning and feature extraction | Not started | 0% |
| Sprint 3 | 6–12 Dec 2026 | Preprocessing, feature selection, model development | Not started | 0% |
| Sprint 4 | 13–20 Dec 2026 | Evaluation, interpretation, and finalization | Not started | 0% |

\* A percentage will be set once the split exists and the label-based EDA has been rerun on the training set.

## Decisions and working principles

- **Split early:** the train/test split is created in Sprint 1, before any analysis that learns from the data. Planned method: stratified 80/20 split by operating cycle, stratified on the combination of the four component labels, `random_state=42`, indices saved to `dataset/splits/`.
- **No separate validation set:** hyperparameter tuning uses cross-validation inside the training set.
- **Test set used once:** the test set is evaluated only in Sprint 4. Do not tune and re-test (that is slow leakage).
- **Feature selection moved to Sprint 3** because it uses labels; it is done on the training set only.
- **Model strategy:** begin with a baseline (Logistic Regression on one target, for example Valve), then add models and targets step by step. The plan lists Logistic Regression, Decision Tree, Random Forest, SVM, and XGBoost.
- **Fair evaluation:** compare models using the same split and appropriate metrics, including per-class recall and macro-F1, not accuracy alone.
- **Raw data is read-only:** `dataset/raw` is never modified. Sprint 1 reports findings without removing, clipping, or altering data.
- **Investigate unusual readings:** do not remove outliers just because they look extreme (see the 240-cycle group in Sprint 1 findings).
- **Figures and tables stay in notebook outputs:** EDA charts and tables are shown inside cell outputs and are no longer saved as PNG/CSV files. `reports/` is kept for final results only (Sprints 3 and 4).
- **Be precise about degradation claims:** condition labels are set on a test rig; they do not show chronological failure progression.
- **Known limitation to report:** cycles were recorded in condition-grouped order, so neighbouring cycles are very similar. A random split may place near-identical cycles in both train and test and make scores look optimistic.
- **Scope:** offline project using public experimental data from a single test rig; no live industrial machinery.

## Sprint 1 — Data Understanding, Split & Exploratory Data Analysis

**Original dates:** 22–28 November 2026 (remaining fixes scheduled 6–8 December)  
**Objective:** Understand the dataset, split it, and explore the training data before any modeling.

### Checklist (done on all data unless stated)

- [x] Download the original UCI dataset and preserve an unchanged raw copy (20 files, 530.5 MiB).
- [x] Inspect the folder and file structure; identify sensor files and label files.
- [x] Confirm the number of operating cycles (2,205), sensor channels (17), measurements per cycle, and sampling frequency.
- [x] Load the files in Python and inspect shapes, data types, sample rows, and cycle counts.
- [x] Check that sensor files and the label file align by cycle (all have 2,205 rows aligned by row position).
- [x] Explore sensor distributions and descriptive statistics (per-cycle means).
- [x] Plot representative raw signals, class-average signals, and sensor relationships.
- [x] Examine the class distribution for each target.
- [x] Record initial data-quality observations.
- [ ] Understand the meaning of each of the 17 sensors. *Partial: the sensor description table uses a generic template sentence instead of real sensor meanings.*
- [ ] **Create the stratified 80/20 train/test split.**
- [ ] **Save the train/test indices in `dataset/splits/`.**
- [ ] **Re-run label-based EDA on the training set only.**

### Work completed

- **22 Nov 2026:** Reviewed the project proposal and development plan; established this progress report.
- **22 Nov 2026:** Built reusable helpers in `src/` (config, data loading, validation, EDA) and the EDA-only per-cycle summary cache (`dataset/processed/eda_cycle_summary.parquet`, 2,205 rows, 68 columns: mean/std/min/max for 17 sensors).
- **22 Nov 2026:** Built and executed `notebooks/01_Data_Understanding.ipynb` and `notebooks/02_EDA.ipynb`.
- **23 Nov 2026:** Last Git commit (`14bda12`, branch `System`).
- **Before 6 Dec 2026:** Notebooks changed so that all figures and tables show inside cell outputs; saved PNG/CSV files and the unused `src/sprint1_runner.py` were deleted. These changes are not committed yet.
- **6 Dec 2026:** Corrected the plan (split moved to Sprint 1), audited the project, and updated the documentation.

### Findings and notes (from all 2,205 cycles)

**Structure and quality**
- The raw folder has 20 files: 17 sensor files, `profile.txt`, `description.txt`, and `documentation.txt`. All sensor files and `profile.txt` have 2,205 rows aligned by row position (there is no ID column).
- No NaN or infinite values were found.
- Each cycle is 60 seconds. Samples per cycle: 6,000 for PS1–PS6 and EPS1 (100 Hz), 600 for FS1–FS2 (10 Hz), 60 for TS1–TS4, VS1, CE, CP, SE (1 Hz).

**Class balance (largest/smallest ratio)**
- Cooler 732 / 732 / 741 (1.012)
- Valve 360 / 360 / 360 / 1125 (3.125, the most imbalanced)
- Pump 1221 / 492 / 492 (2.482)
- Accumulator 808 / 399 / 399 / 599 (2.025)
- Stable flag 1449 / 756 (1.917)

**Row order**
- The four component labels form 144 unique combinations (10 to 230 cycles each).
- Adjacent-row label changes: cooler 2, valve 144, pump 36, accumulator 11. All are far below random-shuffle expectations, so labels are grouped by row. The split must never be done by row slicing.

**Sensor data quality**
- PS4: 1,237 duplicate complete cycles and 1,238 constant cycles. The cause is not yet investigated.
- PS3: 26 constant columns. SE: 8 constant columns.
- PS2, FS1, and SE contain values of 0. SE reaches 100.6%.

**Distributions (per-cycle means)**
- Many sensors show several separate peaks (for example TS1–TS4, CE, PS5, PS6), which matches the condition classes.
- PS1, PS2, PS3, FS1, and SE each show a small separate group of about 240 cycles. This is likely a distinct operating group, not an error.
- PS4 is mostly near 0 (about 1,500 cycles) or near 10 (about 500 cycles).

**Correlations**
- PS5 and PS6 per-cycle means: r = 0.999993. TS1–TS4: r from 0.9983 to 0.9997 with each other. PS1/PS2 and FS1/SE are also very high (about 0.995).
- Temperature sensors are strongly negative with PS5, PS6, FS2, CE, and CP (likely one shared driver: the cooler condition; this is an interpretation, not proven).
- Cooler: CE and CP have Spearman about 0.942; TS1–TS4 between -0.929 and -0.936.
- Pump: SE -0.851 and FS1 -0.847. Accumulator is weak: PS2 -0.302, PS1 -0.283.
- Valve class means are nearly identical for the three faulty classes with simple averages, so valve and accumulator will likely need richer features (std, min, max, RMS).

**Stable flag**
- Means differ slightly (for example PS2 110.124 vs 107.953, EPS1 2509.781 vs 2468.156). The flag describes the measurement state, not a component; its use in modeling is an open question.

**IQR outliers (report-only, nothing removed)**
- 240 each for PS1_mean, PS2_mean, PS3_mean, FS1_mean, SE_mean; 532 for PS4_mean; 10 for EPS1_mean; 5 for VS1_mean; 46 for PS2_max; 3 for PS3_max.
- IQR was computed on all conditions pooled, so many flagged points are probably just fault-class or operating-group differences.

### Known issues / to fix in Sprint 1

| # | Issue | Status |
|---|---|---|
| 1 | Label-based EDA (raw examples, class averages, sensor-target correlations, stable-flag comparison) used all 2,205 cycles instead of the training set only. | VERIFIED |
| 2 | The observation under the distribution plots says PS1 means range "from 0 to 180.9 bar", but the descriptive table shows a minimum of 155.39 and a maximum of 180.92. | VERIFIED |
| 3 | The IQR observation lumps five sensors into one "240 outliers" sentence and omits PS3_max (3). | VERIFIED |
| 4 | The sensor description table uses a generic template sentence instead of real sensor meanings. | VERIFIED |
| 5 | Subplot titles overlap axis labels in the distribution charts (needs `tight_layout`). | VERIFIED |
| 6 | `plot_raw` and `plot_class_average` still take an unused `filename` argument. | VERIFIED |
| 7 | The row-order observation in notebook 01 still refers to an outdated "Sprint 3" split policy. | VERIFIED |
| 8 | PS4 has 1,237 duplicate and 1,238 constant cycles; the cause is not established. | VERIFIED finding, cause UNKNOWN |
| 9 | Whether the five groups of 240 IQR outliers are the same cycles. | SUSPECTED, not checked |
| 10 | The controlled-example cell may use fallback rows (for example row 0 for cooler = 3), so the "other components healthy" condition may not hold for every pick. | SUSPECTED, not checked |
| 11 | Work is not committed to Git (notebooks, `src/utils.py`, deleted files, and docs are uncommitted). | VERIFIED |

### Remaining Sprint 1 tasks (in order)

1. Create the stratified 80/20 cycle split (stratify on the combination of the four component labels, `random_state=42`).
2. Save train and test indices under `dataset/splits/`.
3. Re-run label-based EDA on the training cycles only; keep the test set untouched until Sprint 4.
4. Replace the generic sensor descriptions with sensor-specific meanings.
5. Check whether the five groups of 240 IQR outliers are the same cycles and which labels they share.
6. Investigate PS4 constant cycles against the labels (training set only).
7. Check the controlled-example rows (print the four labels of each chosen row).
8. Fix the notebook text and plot issues (items 2, 3, 5, 6, 7 above).
9. Commit and push the cleaned project to GitHub.

### Sprint 1 deliverables

- [x] Dataset understanding report (`docs/Sprint1_Dataset_Understanding_Report.md`, all-data caveat added)
- [ ] Sensor description table (needs real sensor meanings)
- [x] Target-variable description
- [ ] EDA visualizations (done on all data; train-only re-run pending)
- [x] Initial data-quality observations
- [ ] Saved split indices

### Sprint review

**What went well:** _Add at sprint review._  
**Challenges or blockers:** _Add at sprint review._  
**What I learned:** _Add at sprint review._  
**Changes to the next sprint:** _Add at sprint review._  
**Sprint outcome:** _Pending._

## Sprint 2 — Data Cleaning & Feature Extraction

**Original dates:** 29 November–5 December 2026 (revised: 9–11 December)  
**Objective:** Clean and align the sensor data and extract per-cycle features, producing a dataset ready for machine learning.

### Planned work checklist

- [ ] Decide how to handle missing values, duplicates, constant signals, and unusual values using the **training set only**; document the reasoning. Apply the same rules to the test set.
- [ ] Decide how to treat PS4 duplicate/constant cycles, zero values in PS2/FS1/SE, and SE above 100%. Do not delete cycles blindly, because each cycle carries labels.
- [ ] Align the sensor files by operating cycle and join the correct target labels.
- [ ] Extract per-cycle features for both train and test: mean, standard deviation, minimum, maximum, and RMS (the current EDA cache has no RMS). Consider extra features only if justified, especially for valve and accumulator.
- [ ] Save the train and test feature datasets (one row per cycle) and a reproducible extraction process.
- **Not in this sprint:** feature selection (it uses labels and moves to Sprint 3).

### Work completed

_Pending._

### Findings and decisions

_Pending._ Open questions carried from Sprint 1: PS4 duplicates/constant cycles, zero and 100.6% readings, the 240-cycle group, and whether the stable flag should be used in modeling.

### Sprint 2 deliverables

- [ ] Cleaned and integrated sensor data
- [ ] Feature-extraction implementation
- [ ] Train and test feature datasets (one row per operating cycle)
- [ ] Correct target labels joined to each cycle
- [ ] Data cleaning and feature-engineering notes

### Sprint review

**What went well:** _Pending._  
**Challenges or blockers:** _Pending._  
**What I learned:** _Pending._  
**Changes to the next sprint:** _Pending._  
**Sprint outcome:** _Pending._

## Sprint 3 — Preprocessing, Feature Selection & Model Development

**Original dates:** 6–12 December 2026 (revised: 12–16 December)  
**Objective:** Prepare the training data, select features, and build baseline and comparison models.

### Planned work checklist

- [ ] Encode target labels if necessary; inspect class balance in the training set.
- [ ] Fit scalers (for example StandardScaler) on the **training set only**, ideally inside a scikit-learn `Pipeline`.
- [ ] Feature selection on the training set only (correlated and redundant features such as PS5/PS6 and TS1–TS4); apply the same selection to the test set.
- [ ] Build a simple baseline (Logistic Regression on one target) and record its results.
- [ ] Train Logistic Regression, Decision Tree, Random Forest, SVM, and XGBoost; expand to all four targets only after the baseline works.
- [ ] Tune hyperparameters using cross-validation **inside the training set** (no separate validation set).
- [ ] Save the fitted pipelines and models with clear names.

### Work completed

_Pending._

### Experiment log

| Date | Target | Model | Validation method | Key metric(s) | Notes |
|---|---|---|---|---|---|
| — | — | — | — | — | No model experiments yet |

### Sprint 3 deliverables

- [ ] Documented preprocessing and split
- [ ] Baseline performance results
- [ ] Trained comparison models
- [ ] Hyperparameter-tuning results
- [ ] Saved fitted models and preprocessing components

### Sprint review

**What went well:** _Pending._  
**Challenges or blockers:** _Pending._  
**What I learned:** _Pending._  
**Changes to the next sprint:** _Pending._  
**Sprint outcome:** _Pending._

## Sprint 4 — Evaluation, Interpretation & Finalization

**Original dates:** 13–20 December 2026 (revised: 17–20 December)  
**Objective:** Evaluate models fairly, interpret useful patterns, explain limitations, and prepare the final project materials.

### Planned work checklist

- [ ] Evaluate the selected models on the untouched test set, **once**.
- [ ] Report accuracy, precision, recall, F1-score, and confusion matrices; include macro-F1 and per-class recall.
- [ ] Compare models consistently for each target.
- [ ] Analyze feature importance and identify the most useful sensors.
- [ ] Discuss class imbalance, similarity of neighbouring cycles, single-test-rig limits, and generalization to real industrial settings.
- [ ] Make only claims supported by the data and experiments (be careful with "early-stage degradation").
- [ ] Save only the final figures and result tables needed for the report in `reports/`.
- [ ] Finalize code, report, and presentation.

### Work completed

_Pending._

### Final results summary

| Target | Selected model | Test metric(s) | Most useful features | Notes / limitations |
|---|---|---|---|---|
| Cooler | Pending | Pending | Pending | Pending |
| Valve | Pending | Pending | Pending | Pending |
| Pump | Pending | Pending | Pending | Pending |
| Accumulator | Pending | Pending | Pending | Pending |

### Sprint 4 deliverables

- [ ] Final model-evaluation results
- [ ] Model-comparison report
- [ ] Feature-importance or interpretation results
- [ ] Selected and saved model pipeline(s)
- [ ] Final project report and presentation
- [ ] Organized project code and files

### Sprint review

**What went well:** _Pending._  
**Challenges or blockers:** _Pending._  
**What I learned:** _Pending._  
**Future improvements:** _Pending._  
**Sprint outcome:** _Pending._

## Ongoing project log

| Date | Sprint | Work completed / result | Decision or next action |
|---|---|---|---|
| 22 Nov 2026 | Planning / Sprint 1 | Reviewed the proposal and development plan; clarified data-leakage, staged-modeling, outlier, and degradation-claim considerations. | Begin Sprint 1 by obtaining and inspecting the dataset. |
| 22 Nov 2026 | Sprint 1 | Built `src/` helpers, the EDA-only cache (2,205 rows, 68 columns), and executed `01_Data_Understanding` and `02_EDA` on all data. | Review findings; check leakage risk. |
| 23 Nov 2026 | Sprint 1 | Last Git commit (`14bda12`) on branch `System`. | Later changes are uncommitted. |
| 6 Dec 2026 | Planning | Found a data-leakage risk in the original plan (feature selection before the split; label-based EDA on all data). Plan corrected: split moved to Sprint 1, feature selection moved to Sprint 3, validation set replaced by cross-validation inside train. | Create the split next; compressed schedule agreed (see above). |
| 6 Dec 2026 | Sprint 1 | Notebooks now show figures and tables inline; saved PNG/CSV files and `src/sprint1_runner.py` deleted. | Keep `reports/` for final results only. |
| 6 Dec 2026 | Sprint 1 | Project audit and documentation update completed. Notebook outputs inspected (zero error cells); notebooks not re-run. | Work through the remaining Sprint 1 tasks, then commit. |

## How to keep this report current

1. Add dated entries to **Ongoing project log** as work happens.
2. Check off sprint tasks only after completing them.
3. Add actual findings, code or notebook references, and decisions to the relevant sprint section.
4. At each sprint end, complete the sprint review and update the status table.
5. Keep planned work separate from completed work; do not fill in results before experiments are run.
