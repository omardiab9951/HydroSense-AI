# **Project Name: HydroSense AI**

AI-Based Condition Monitoring and Fault Diagnosis of Industrial Hydraulic Systems

I recommend **HydroSense AI** because it is short, professional, easy to remember, and reflects the project's use of sensor data and AI to monitor hydraulic system health.

# **Project Development Plan — Agile with 4 Sprints**

4 Sprints

29 Days

22 Nov – 20 Dec 2026

My recommendation is to develop this project using an **Agile Iterative Workflow**.

This means we won't try to build the entire project at once. Instead, we'll divide the work into four smaller development cycles called *Sprints*.

At the end of every sprint, we should have a working result that we can review before moving forward.

> **Golden rule:** Anything that *learns* from the data (EDA conclusions, cleaning rules, feature selection, scaling, model training) uses the **training set only**. The test set is touched **once**, at the very end (Sprint 4).

## **1. Overall project roadmap**

1. **Sprint 1 — Data Understanding, Train/Test Split & EDA**

   22 Nov – 28 Nov

   Understand the dataset, split it early, then explore the training data only.

   Deliverable: EDA Report + saved split indices
2. **Sprint 2 — Data Cleaning & Feature Extraction**

   29 Nov – 5 Dec

   Clean and integrate sensor data, extract statistical features, and create an ML-ready dataset.

   Deliverable: Feature Dataset (train and test)
3. **Sprint 3 — Preprocessing, Feature Selection & Model Training**

   6 Dec – 12 Dec

   Scale, select features (train only), train multiple ML algorithms, and tune their parameters.

   Deliverable: Trained ML Models
4. **Sprint 4 — Final Evaluation & Interpretation**

   13 Dec – 20 Dec

   Evaluate once on the test set, compare results, interpret predictions, and finalize the project.

   Deliverable: Final ML Pipeline & Report

## **2. Detailed sprint plan**

### **Sprint 1: Data Understanding, Train/Test Split & EDA**

22 November – 28 November

**Main objective:** Understand the hydraulic dataset, then split it *before* any analysis that learns from it.

**Step A: Dataset acquisition and understanding (all data, structure only)**

1\. Dataset acquisition

- Download the original UCI dataset.
- Extract the files.
- Understand the folder structure.
- Identify sensor files and condition-label files.

2\. Data understanding

- Understand the 17 sensor channels.
- Understand the four target variables.
- Understand what an operating cycle represents (60 seconds).
- Identify the number of cycles (2,205) and measurements per sensor.
- Understand the sampling frequency of each sensor.

**Step B: Structural checks (all data, no labels used for decisions)**

- Load sensor files using Python and Pandas.
- Check dimensions and data types.
- Inspect the first and last observations.
- Check whether files have consistent cycle counts.
- Check for missing values and duplicates (only *detect* them here, do not fix them yet).

**Step C: Train/Test Split (do it now)**

- Use a **stratified 80/20 split** by operating cycle, so every condition class appears in both sets.
- Save the train and test indices to a file so the split is reproducible and never changes.
- Put the test set aside. Do not look at it again until Sprint 4.
- Note: cycles were recorded in sequence on a test rig, so neighbouring cycles may look similar. Mention this as a limitation in the report.

**Step D: Exploratory Data Analysis (training set only)**

- Analyze sensor distributions.
- Calculate descriptive statistics.
- Visualize sensor signals over time.
- Investigate relationships between sensors.
- Analyze the distribution of the four target variables.
- Identify possible patterns associated with component degradation.

**Expected deliverables:**

- Dataset understanding report.
- Sensor description table.
- Target-variable description.
- EDA visualizations (training set).
- Initial data quality observations.
- Saved train/test split indices.

**Sprint completion criteria:** We understand what every sensor measures, what every target represents, how the dataset is organized, and the train/test split is fixed and saved.

### **Sprint 2: Data Cleaning & Feature Extraction**

29 November – 5 December

**Main objective:** Transform the raw sensor measurements into a structured dataset suitable for Machine Learning, one row per cycle.

Tasks:

1\. Data cleaning (rules decided from the training set only)

- Decide how to handle missing values, duplicates, and unusual sensor readings based on the **training set**.
- Do not assume every unusual measurement is an error. Industrial sensors fluctuate naturally, so investigate before removing anything.
- Apply the *same* rules to the test set, without learning anything from it.

2\. Data integration

- Combine the measurements from different sensor files.
- Align sensor measurements according to their operating cycles.
- Associate each cycle with its correct component condition labels.

3\. Feature extraction (per cycle, for both train and test)

Extract statistical features from each sensor signal:

| Feature            | Meaning                  |
| ------------------ | ------------------------ |
| Mean               | Average measurement      |
| Standard deviation | Measurement variability  |
| Minimum            | Lowest measurement       |
| Maximum            | Highest measurement      |
| RMS                | Overall signal magnitude |

This is safe on both sets because each cycle is processed independently and nothing is learned across cycles. We can investigate additional features if they provide useful information.

4\. Save the feature datasets (train and test), one row per cycle.

> Feature *selection* is **not** done here. It uses the labels, so it moves to Sprint 3, after the split.

**Expected deliverables:**

- Cleaned and integrated sensor data.
- Feature extraction implementation.
- Train and test feature datasets, one row per operating cycle.
- Target labels associated with each cycle.
- Data cleaning and feature engineering report.

**Sprint completion criteria:** We have a structured dataset where each row represents an operating cycle, its extracted sensor features, and its corresponding component condition labels.

### **Sprint 3: Preprocessing, Feature Selection & Model Training**

6 December – 12 December

**Main objective:** Prepare the training data and train different Machine Learning algorithms to predict hydraulic component conditions.

Tasks:

1\. Data preprocessing (fit on train, apply to test)

- Encode target labels if necessary.
- Investigate class imbalance (in the training set).
- Fit scalers (e.g. StandardScaler) on the **training set only**, then transform both sets.
- Best practice: put preprocessing steps inside a scikit-learn `Pipeline`.

2\. Feature selection (training set only)

- Investigate highly correlated features.
- Identify redundant or irrelevant features.
- Keep useful features, and apply the same selection to the test set.

3\. Baseline model development

Start with one simple model (Logistic Regression) on one target (e.g. Valve) to establish a performance baseline.

4\. Train different ML algorithms

| Algorithm           | Purpose                                |
| ------------------- | -------------------------------------- |
| Logistic Regression | Baseline classification                |
| Decision Tree       | Learn decision rules                   |
| Random Forest       | Ensemble classification                |
| SVM                 | Find classification boundaries         |
| XGBoost             | Advanced boosting-based classification |

5\. Hyperparameter tuning

- Experiment with different model parameters.
- Use **cross-validation inside the training set**. There is no separate validation set, because cross-validation plays that role.
- Select suitable model configurations.

6\. Expand to all four targets (only after the baseline works)

- Cooler condition.
- Valve condition.
- Pump condition.
- Accumulator condition.

Don't start with 20 classifiers at once. Establish the baseline first, then expand systematically.

**Expected deliverables:**

- Preprocessed training data.
- Baseline performance results.
- Five trained ML algorithms.
- Hyperparameter tuning results.
- Saved trained models (Joblib).

**Sprint completion criteria:** All selected algorithms have been trained and are ready for final evaluation. The test set has still not been used.

### **Sprint 4: Final Evaluation, Interpretation & Finalization**

13 December – 20 December

**Main objective:** Determine which models perform best and understand why.

Tasks:

1. Final model evaluation (the test set is used here, once)

   Evaluate the models using:

   | Metric | What does it tell us? |
   |---|---|
   | Accuracy | Overall correct predictions |
   | Precision | How many predicted faults were correct |
   | Recall | How many actual faults were detected |
   | F1-score | Balance between precision and recall |
   | Confusion Matrix | Correct and incorrect predictions by class |

   Important: once you see test results, do not go back, tune the model, and test again. That is slow data leakage.
2. Model comparison
   - Compare all five algorithms.
   - Identify the best model for each component.
   - Investigate performance across different condition classes.
   - Examine the impact of class imbalance.
3. Model interpretation
   - Calculate feature importance.
   - Identify which sensors contribute most to predictions.
   - Investigate the most influential sensor measurements.
4. Final analysis
   - Discuss the results.
   - Identify limitations (including similarity between neighbouring cycles).
   - Explain potential industrial applications.
   - Discuss possible future improvements.
   - Be careful with the term *early-stage degradation*. Claim it only if experiments support it.
5. Final project documentation
   - Document the complete ML pipeline.
   - Prepare visualizations and comparison tables.
   - Prepare the final report and presentation.
   - Organize the project code and files.

**Expected deliverables:**

- Final model evaluation results.
- Model comparison report.
- Feature importance visualizations.
- Final selected models.
- Complete project documentation.
- Final presentation.

**Sprint completion criteria:** We have a complete, evaluated, and documented Machine Learning project.

## **3. Data leakage rules at a glance**

| Step | Data used |
|---|---|
| Understanding files, sensors, labels | All data |
| Shape, missing values, duplicates (detect only) | All data |
| **Train/Test split** | **Right after the structural checks** |
| EDA | Train only |
| Cleaning rules (outliers, imputation) | Learned on train, applied to both |
| Feature extraction | Either (processed per cycle) |
| Feature selection | Train only |
| Scaling | Fit on train, transform both |
| Hyperparameter tuning | Cross-validation inside train |
| Final evaluation | Test set, once |

## **4. Recommended project technology stack**

These are the tools I recommend using throughout the project.

| Tool / Library   | Purpose                                    |
| ---------------- | ------------------------------------------ |
| Python           | Main programming language                  |
| Jupyter Notebook | Experimentation and analysis               |
| Pandas           | Data loading and manipulation              |
| NumPy            | Numerical operations                       |
| Matplotlib       | Data visualization                         |
| Seaborn          | Statistical visualization                  |
| Scikit-learn     | ML preprocessing, training, and evaluation |
| XGBoost          | Gradient boosting model                    |
| Joblib           | Saving trained models                      |
| Git & GitHub     | Version control and project collaboration  |

## **5. Recommended project folder structure**

I recommend organizing your project from the beginning:

```
HydroSense-AI/
│
├── dataset/
│   ├── raw/
│   ├── splits/              # saved train/test indices
│   └── processed/
│
├── notebooks/
│   ├── 01_Data_Understanding_and_Split.ipynb
│   ├── 02_EDA_Train_Only.ipynb
│   ├── 03_Data_Cleaning.ipynb
│   ├── 04_Feature_Extraction.ipynb
│   ├── 05_Preprocessing_and_Feature_Selection.ipynb
│   ├── 06_Model_Training.ipynb
│   └── 07_Model_Evaluation.ipynb
│
├── src/
│   ├── data_processing.py
│   ├── feature_extraction.py
│   ├── preprocessing.py
│   └── model_training.py
│
├── models/
│
├── reports/
│   ├── figures/
│   └── results/
│
├── requirements.txt
└── README.md
```

## **6. Important recommendations before starting**

There are five things I want us to pay special attention to.

**1. Avoid data leakage.**

Split operating cycles into training and testing sets early (end of Sprint 1). Do not allow information from the test set to influence EDA, cleaning, feature selection, scaling, or model training.

**2. Don't immediately train five algorithms on four targets.**

That could mean 20 different classifiers. We should first establish a working baseline, then expand systematically.

**3. Don't assume that every unusual measurement is an error.**

Industrial sensor readings can naturally fluctuate. We must investigate before removing outliers.

**4. Be careful with the term early-stage degradation.**

The dataset provides different component operating conditions, but that does not automatically mean it provides chronological failure progression. We should only claim early degradation detection if our experiments support it.

**5. Mention the sequential-cycle similarity as a limitation.**

Cycles were recorded in order on a test rig, so neighbouring cycles may be very similar. This can make test scores look better than real-world performance.

## **7. Final Agile schedule**

## **HydroSense AI — Project Timeline**

22 November – 20 December 2026

**Sprint 1**

22–28 Nov

Data Understanding, Split & EDA

**Sprint 2**

29 Nov–5 Dec

Cleaning & Feature Extraction

**Sprint 3**

6–12 Dec

Preprocessing, Selection & Model Training

**Sprint 4**

13–20 Dec

Final Evaluation & Finalization

**My final advice:** Follow this order and don't rush into model training. Splitting the data correctly and preparing it carefully are just as important as choosing the best ML algorithm.

We'll work through the sprints one by one, and I will help you understand every step, its purpose, and its implementation.
