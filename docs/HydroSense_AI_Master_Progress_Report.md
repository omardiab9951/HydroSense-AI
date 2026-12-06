# HydroSense AI - Master Progress Report

## Project at a glance

| Item | Details |
|---|---|
| Project | HydroSense AI |
| Goal | Condition monitoring and fault diagnosis of industrial hydraulic systems |
| Dataset | UCI Condition Monitoring of Hydraulic Systems; one experimental hydraulic test rig |
| Dataset license | CC BY 4.0 |
| Current status | Sprint 1 partially complete; Sprints 2-4 not started |

## Goal and data-use rule

Understand the UCI hydraulic-system sensor data and develop a careful, reproducible condition-monitoring workflow. The data describe conditions set on one test rig; they do not establish chronological deterioration or automatic generalization to other equipment.

Anything learned from data, including label-based EDA, cleaning rules, feature selection, scaling, and training; use training data only. The held-out test set is used once, for Sprint 4 final evaluation. Structural checks may use all raw data.

## Corrected plan and schedule

| Sprint | Scope | Original window | Compressed schedule agreed 2026-12-06 |
|---|---|---|---|
| Sprint 1 - Data understanding, structural checks, split, and training-only EDA | Check raw structure across all data; make a stratified 80/20 split by cycle, stratifying on the combination of the four component labels with `random_state=42`; save indices in `dataset/splits/`; run label-based EDA on training cycles only. | 22-28 Nov | Fixes 6-8 Dec |
| Sprint 2 - Train-guided cleaning and per-cycle feature extraction | Decide cleaning rules from training data and apply them to both sets; extract mean, standard deviation, minimum, maximum, and RMS per cycle. No feature selection. | 29 Nov-5 Dec | 9-11 Dec |
| Sprint 3 - Training-only preprocessing, feature selection, and model development | Fit scaler and select features using training data only; establish a baseline; evaluate Logistic Regression, Decision Tree, Random Forest, SVM, and XGBoost using cross-validation inside training data. Do not create a separate validation set. | 6-12 Dec | 12-16 Dec |
| Sprint 4 - Final test evaluation and delivery | Use the test set once for final evaluation, interpretation, and documentation. | 13-20 Dec | 17-20 Dec |

## Progress snapshot

| Sprint | Status | Completion |
|---|---|---:|
| Sprint 1 | Partially complete | In progress |
| Sprint 2 | Not started | 0% |
| Sprint 3 | Not started | 0% |
| Sprint 4 | Not started | 0% |

## Sprint 1 - Data understanding and structural checks (22-28 Nov; fixes 6-8 Dec)

**Status: Partially complete.** The current understanding, structural checks, and EDA were run on all 2,205 cycles. The EDA outputs are an all-data baseline and must not be treated as training-only results. The stratified split, persisted cycle indices, and training-only rerun of label-based EDA remain pending.

### Completed baseline work

- [x] Inventory and inspect the raw-data structure; raw files remain unchanged.
- [x] Describe the configured sensors and target labels.
- [x] Check expected file shapes, row alignment, and missing values across the dataset.
- [x] Report class counts and label combinations; inspect row ordering.
- [x] Run all-data descriptive, signal, correlation, target-relationship, stable-flag, and IQR EDA as a baseline.
- [x] Build the existing all-cycle EDA cache for 17 sensors (2,205 rows and 68 mean/std/min/max columns).
- [x] Execute both notebooks; their current outputs contain charts and tables inline, with zero error cells.
- [x] Document the verified findings from the baseline.

### Remaining Sprint 1 tasks

- [ ] Create the stratified 80/20 cycle split using the four-component-label combination and `random_state=42`.
- [ ] Save the train and test cycle indices under `dataset/splits/`.
- [ ] Re-run label-based EDA using training cycles only; reserve test data for Sprint 4.
- [ ] Rewrite the sensor description table with actual sensor meanings.
- [ ] Check whether the five groups reported with 240 IQR outliers refer to the same cycles; this has not been established.
- [x] Update project documentation to the audited status and corrected plan (2026-12-06).

### Verified baseline findings

- The raw folder contains 20 files totaling 530.5 MiB: 17 sensor files, `profile.txt`, `description.txt`, and `documentation.txt`. Sensor and profile rows align by position across 2,205 cycles.
- The structural checks reported no NaN or infinite values and no row-count or shape mismatches.
- Class counts: cooler 732/732/741 (largest/smallest ratio 1.012); valve 360/360/360/1125 (3.125); pump 1221/492/492 (2.482); accumulator 808/399/399/599 (2.025); stable 1449/756 (1.917).
- The four component targets have 144 unique label combinations. Adjacent-row changes were cooler 2, valve 144, pump 36, and accumulator 11, far below random-shuffle expectations.
- PS4 has 1,237 duplicate complete cycles and 1,238 constant cycles. PS3 has 26 constant columns; SE has 8.
- PS5 and PS6 per-cycle means have Pearson r = 0.999993. TS1-TS4 means have pairwise correlations from 0.9983 to 0.9997.
- CE and CP have Spearman correlations of 0.942 and 0.942 with cooler labels. TS1-TS4 have correlations from -0.929 to -0.936 with cooler labels. Selected accumulator relationships are weaker: PS2 -0.302 and PS1 -0.283.
- Stable-flag counts are 1,449 for stable=0 and 756 for stable=1. Documented means for stable=0 versus stable=1 were CE 31.427 vs 31.054, PS2 110.124 vs 107.953, EPS1 2509.781 vs 2468.156, and TS1 45.592 vs 45.104; these are descriptive comparisons only.
- The notebook's displayed IQR table reports 240 each for PS1_mean, PS2_mean, PS3_mean, FS1_mean, and SE_mean; 532 for PS4_mean; 10 for EPS1_mean; 5 for VS1_mean; 46 for PS2_max; and 3 for PS3_max. Whether the five sets of 240 refer to the same cycle identities has not been checked.
- Findings apply to a single experimental test rig; labels do not imply chronological failure progression.

## Known issues / to fix in Sprint 1

These issues were confirmed by inspecting the current notebooks, embedded outputs, source files, and report folders:

1. Label-based EDA currently uses all 2,205 cycles. In the EDA notebook, raw examples, class averages, sensor-target correlations, and stable-flag comparisons are computed against the full profile. Re-run those analyses on training cycles after the split.
2. The distribution observation says PS1 cycle means range from 0 to 180.9 bar. Its adjacent descriptive table reports a minimum of 155.391547 and a maximum of 180.922709 for PS1 means; the observation is inconsistent with that table.
3. The IQR prose groups five counts of 240 together. The table confirms each count is 240, but shared cycle identities were not checked. It also reports PS3_max=3, which the prose omits.
4. The sensor-description table uses a generic template such as "Records pressure in each 60-second cycle" rather than a specific meaning for each sensor.
5. The low-rate distribution figure has visibly overlapping subplot titles. The `plot_raw` and `plot_class_average` notebook helpers also accept a `filename` argument that is unused.
6. `src/sprint1_runner.py` is absent from the working tree and no notebook or current `src/` file imports it.
7. The PS4 duplicate and constant-cycle counts are confirmed, but their cause is not established in the checked material.
8. The data-understanding notebook still has outdated split-timing wording in its row-order observation. The requested scope for this update permits documentation edits only, so notebook text was not changed.

Figures and tables are shown in notebook cell outputs. The checked `reports/figures/` and `reports/results/` folders contain only `.gitkeep` files; no PNG or result CSV files remain there. The current all-cycle Parquet summary is retained as an EDA cache and is not the Sprint 2 feature dataset.

## Working principles

- Keep `dataset/raw` unchanged.
- Do not use the test set for EDA-driven decisions, cleaning, feature selection, scaling, or training; evaluate on it once in Sprint 4.
- The existing per-cycle summary is an all-cycle EDA cache, not a training feature set.
- Condition labels describe test-rig settings/states, not a failure timeline.
- Review fields are for the student to complete at sprint review.

## Sprint 2 - Train-guided cleaning and feature extraction (29 Nov-5 Dec; compressed 9-11 Dec)

**Status: Not started.** Decide cleaning rules using training data, apply them consistently to train and test, and extract per-cycle mean, standard deviation, minimum, maximum, and RMS. Do not perform feature selection in this sprint.

### Sprint review

- Sprint review:
- What went well:
- What was difficult:
- Student reflection:

## Sprint 3 - Preprocessing, feature selection, and model development (6-12 Dec; compressed 12-16 Dec)

**Status: Not started.** Fit preprocessing on training data only; select features using training data only; establish a baseline and evaluate Logistic Regression, Decision Tree, Random Forest, SVM, and XGBoost with cross-validation inside the training set. Do not create a separate validation set.

### Sprint review

- Sprint review:
- What went well:
- What was difficult:
- Student reflection:

## Sprint 4 - Final test evaluation, interpretation, and delivery (13-20 Dec; compressed 17-20 Dec)

**Status: Not started.** Use the held-out test set once for final evaluation, then interpret results and complete documentation.

### Sprint review

- Sprint review:
- What went well:
- What was difficult:
- Student reflection:

## Progress log

| Date | Work | Result |
|---|---|---|
| 2026-11-22 | Sprint 1 data understanding and EDA | All-data structural checks and exploratory findings recorded; reports produced. |
| 2026-12-06 | Audit current project state and update documentation | Confirmed both notebooks have inline chart/table outputs and zero error cells; report folders contain only `.gitkeep`; no split folder or split implementation exists; all-data EDA, PS1 observation mismatch, IQR counts, generic sensor descriptions, plot-title overlap, unused plot arguments, and Sprint 1 work still outstanding were documented. Updated these docs to the corrected plan and partially complete status. No code, notebooks, or data were changed. |
