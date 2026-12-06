# HydroSense AI

## AI-Based Condition Monitoring and Fault Diagnosis of Industrial Hydraulic Systems

HydroSense AI uses the UCI Condition Monitoring of Hydraulic Systems dataset for offline condition monitoring experiments on one hydraulic test rig. The dataset is licensed under CC BY 4.0; attribute Nikolai Helwig, Eliseo Pignanelli, Andreas Schutze, and ZeMA gGmbH when using it.

The project is currently **partway through Sprint 1**. The existing understanding, structural checks, and exploratory analysis were run on all 2,205 cycles. The agreed stratified split, saved indices, and train-only rerun of label-based EDA are still pending.

## Project layout

- `dataset/raw/`: source data; leave unchanged.
- `dataset/processed/`: currently contains the pre-split EDA cycle-summary cache.
- `dataset/splits/`: planned location for saved train/test cycle indices; not created yet.
- `notebooks/`: data understanding and EDA notebooks.
- `src/`: paths, loading, validation, EDA, and plotting-style utilities.
- `reports/figures/` and `reports/results/`: kept empty; figures and tables appear in notebook cell outputs.
- `docs/`: project plan, progress, and Sprint 1 report.

## Modeling data rule

Anything learned from data, including label-based EDA, cleaning rules, feature selection, scaling, and training; use the training set only. The test set is held back and used once for final evaluation in Sprint 4. Structural checks may cover the full raw dataset.

## Corrected plan

| Sprint | Work | Original window | Compressed schedule agreed 2026-12-06 |
|---|---|---|---|
| 1 | Data understanding and structural checks on all data; stratified 80/20 cycle split using the combination of the four component labels (`random_state=42`); save indices to `dataset/splits/`; EDA on training cycles only. | 22-28 Nov | Fixes 6-8 Dec |
| 2 | Decide cleaning rules from training data, apply them to both sets, and extract per-cycle mean, standard deviation, minimum, maximum, and RMS features. No feature selection. | 29 Nov-5 Dec | 9-11 Dec |
| 3 | Fit preprocessing on training data only; select features on training data only; establish a baseline and evaluate Logistic Regression, Decision Tree, Random Forest, SVM, and XGBoost with cross-validation inside training data. No separate validation set. | 6-12 Dec | 12-16 Dec |
| 4 | Evaluate once on the held-out test set, interpret results, and finalize documentation. | 13-20 Dec | 17-20 Dec |

Sprint 1 split indices will be stored under `dataset/splits/`. The present EDA cache summarizes all cycles and is not a training feature set; regenerate any label-based EDA after the split using training cycles only.

## Current Sprint 1 status

**Partially complete.** Data understanding, structural checks, and the initial EDA are complete as an all-data baseline. The split, its saved indices, and the training-only EDA rerun remain outstanding. Sprints 2-4 have not started.

The executed notebooks currently show their charts and tables in cell outputs. They do not save report PNG or CSV outputs. The checked report folders contain only `.gitkeep` files.

## Windows setup

The notebooks use the Anaconda interpreter and Jupyter kernel `hydrosense`, registered to `C:\Users\o3995\anaconda3\python.exe`.

```powershell
C:\Users\o3995\anaconda3\python.exe -m pip install -r requirements.txt
C:\Users\o3995\anaconda3\python.exe -m ipykernel install --user --name hydrosense --display-name "Python (hydrosense)"
C:\Users\o3995\anaconda3\python.exe -m jupyter lab
```

In VS Code, select **Python (hydrosense)**. The raw UCI files belong directly in `dataset/raw/` or in its single extracted child directory; `src.config` locates the folder containing `profile.txt`.

The existing cache `dataset/processed/eda_cycle_summary.parquet` contains per-cycle mean, standard deviation, minimum, and maximum for the full 2,205-cycle baseline. It is for EDA only, not the Sprint 2 feature set. No RMS feature is currently represented in that cache.

## Project scope

This project supports offline experiments on a hydraulic test rig. It is not validated for factory equipment and does not make deployment or safety claims. It classifies component conditions and does not predict remaining useful life (RUL).
