# Sprint 1 Status

**Current status (2026-12-06): Partially complete.** The existing data understanding, structural checks, and EDA were completed on all 2,205 cycles. The stratified 80/20 split, saved indices, and training-only rerun of label-based EDA are pending. Sprints 2-4 have not started.

## Remaining Sprint 1 tasks

- [ ] Create a stratified 80/20 split by cycle using the combination of the four component labels and `random_state=42`.
- [ ] Save train/test cycle indices under `dataset/splits/`.
- [ ] Re-run label-based EDA using training cycles only; keep test data for one Sprint 4 evaluation.
- [ ] Replace the generic sensor-description text with sensor-specific meanings.
- [ ] Check whether the five sets of 240 IQR outliers share cycle identities.
- [x] Update the project documentation to match the audit and corrected plan (2026-12-06).

## Confirmed issues

- Current label-based EDA was calculated from all 2,205 cycles.
- The PS1 distribution observation says cycle means start at 0 bar, while the descriptive table gives a minimum of 155.391547 and maximum of 180.922709 bar.
- The IQR table gives 240 each for PS1_mean, PS2_mean, PS3_mean, FS1_mean, and SE_mean; identities of those cycles have not been compared. The table also has PS4_mean 532, EPS1_mean 10, VS1_mean 5, PS2_max 46, and PS3_max 3.
- Sensor meanings use a generic group-based sentence.
- The low-rate distribution figure has visibly overlapping subplot titles; `plot_raw` and `plot_class_average` accept unused `filename` arguments.
- The current workspace has no `src/sprint1_runner.py` and no notebook or source imports it.
- The cause of PS4's 1,237 duplicate complete cycles and 1,238 constant cycles is not established in the checked material.
- The data-understanding notebook still contains outdated split-timing wording; notebook changes were outside the documentation-only scope of the 2026-12-06 update.

## Historical work log

### 2026-11-22 - Phase 0: Audit
- What was done: Recorded the raw-data baseline (20 files, 530.5 MiB), stopped stale pip processes for the project `.venv`, confirmed the existing `hydrosense` kernel, and audited the source structure.
- What remains: At that time, complete Sprint 1 helpers, rebuild and execute notebooks, write the report, and verify deliverables.

### 2026-11-22 - Phase 1: Src helpers
- What was done: Verified existing EDA helpers, ran a low-rate smoke test for cycle summaries and IQR counts, and built the 2,205-row EDA-only cache for all 17 sensors (68 mean/std/min/max columns).
- What remains: At that time, rebuild notebooks and complete written documentation.

### 2026-11-22 - Phase 2: Data-understanding notebook
- What was done: Rebuilt and executed `notebooks/01_Data_Understanding.ipynb` with the `hydrosense` kernel. Generated inventory, sensor/target tables, validation, slices, distributions, combinations, row-order, and quality outputs in notebook cells.
- What remains: At that time, synchronize the EDA notebook and written deliverables.

### 2026-11-22 - Phase 3: EDA notebook
- What was done: Rebuilt and executed `notebooks/02_EDA.ipynb` with the `hydrosense` kernel. Generated 25 figures and descriptive, correlation, relationship, stable-flag, and IQR outputs.
- What remains: At that time, complete the written report, progress updates, cleanup, and verification.

### 2026-11-22 - Phase 4: Written deliverable
- What was done: Created the Sprint 1 dataset-understanding report from the then-current analysis outputs.
- What remains: At that time, final cleanup and verification.

### 2026-11-22 - Phase 5: Progress report
- What was done: Updated the Sprint 1 status and progress report; sprint-review fields were left for the student.
- What remains: At that time, final verification and cleanup.

### 2026-11-22 - Phase 6: Cleanup and verification
- What was done: Removed notebook build helpers and stale logs, updated run instructions, and confirmed both notebooks had embedded outputs with no error cells.
- What remains: The historical note said none at that point; the 2026-12-06 audit identifies the split and train-only EDA work listed above.

### 2026-12-06 - Current audit and documentation update
- What was done: Audited the tree, Git status/history, report folders, notebook sources and outputs, current `src/` imports, split paths, and EDA cache. Updated only documentation to match the corrected plan and current partially complete status.
- What remains: Create and save the split, rerun label-based EDA on training cycles only, correct the sensor descriptions, and compare IQR outlier cycle identities.
