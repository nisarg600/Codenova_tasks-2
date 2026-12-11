# DATA QUALITY AUDIT REPORT

**Project Title:** Healthcare / Survey Data Cleaning & Audit  
**Author:** Nisarg Pawar

---

## 1. Introduction

The objective of this project is to inspect, clean, standardize, and audit a healthcare and lifestyle survey dataset using Python. Raw survey datasets frequently contain duplicate submissions, inconsistent text casing, non-standard attribute naming, synthetic interpolation artifacts, and extreme statistical values. By systematically profiling the raw data, applying reproducible cleaning transformations, and auditing the resulting dataset against the untouched original source, this project quantifies measurable improvements in data quality while preserving data integrity.

---

## 2. Dataset Description

| Property | Details |
| :--- | :--- |
| **Dataset Name** | Estimation of Obesity Levels Based on Eating Habits and Physical Condition |
| **Data Source** | UCI Machine Learning Repository (Dataset ID: 544) — Survey respondents from Mexico, Peru, and Colombia (23% direct web survey responses, 77% synthetic SMOTE-generated records) |
| **Raw File Path** | `data/raw/original_dataset.csv` |
| **Cleaned File Path** | `data/cleaned/cleaned_dataset.csv` |
| **Total Records (Raw / Cleaned)** | 2,111 raw records / 2,087 cleaned unique records |
| **Total Attributes** | 17 attributes (16 explanatory features + 1 target class `NObeyesdad`) |
| **Data Types** | 8 numeric (`float64`) attributes (`Age`, `Height`, `Weight`, `FCVC`, `NCP`, `CH2O`, `FAF`, `TUE`) and 9 categorical (`str`/`object`) attributes (`Gender`, `family_history_with_overweight`, `FAVC`, `CAEC`, `SMOKE`, `SCC`, `CALC`, `MTRANS`, `NObeyesdad`) |

---

## 3. Tools and Technologies

- **Python 3.14.7** — Core programming language
- **Pandas (3.1.2)** — Tabular data loading, profiling, deduplication, and transformation
- **NumPy (2.5.4)** — Numerical indexing and type selection
- **SciPy (1.18.1)** — Z-score computation for statistical outlier detection
- **Matplotlib (3.11.2)** — Base plotting and figure export
- **Seaborn (0.13.2)** — Boxplots and distribution KDE comparison plots
- **Missingno (0.5.2)** — Missing-value bar and matrix visualizations
- **Jupyter Notebook / nbconvert** — Interactive analysis and reproducible execution
- **ReportLab** — Automated PDF audit report generation

---

## 4. Data Quality Assessment

An automated and visual inspection of `data/raw/original_dataset.csv` evaluated five data quality dimensions:

1. **Missing Value Detection:**
   - All 17 columns contained **0 missing values** (`0.00%` missingness across 2,111 rows, totaling 35,887 non-null cells).
2. **Duplicate Record Detection:**
   - **24 exact duplicate rows** were detected (`df.duplicated().sum() == 24`, involving 33 total rows across repeated groups such as identical `Female, Age 21, Height 1.52, Weight 42.0` and `Female, Age 16, Height 1.66, Weight 58.0` submissions).
3. **Data Type Validation:**
   - Numeric physical measurements (`Age`, `Height`, `Weight`) and ordinal lifestyle scores (`FCVC`, `NCP`, `CH2O`, `FAF`, `TUE`) were properly typed as `float64`.
   - Categorical survey responses were typed as strings (`str`/`object`).
4. **Formatting Inconsistencies:**
   - **Column names:** 16 of 17 column headers used uppercase or mixed-case conventions (`Gender`, `FAVC`, `NObeyesdad`, `family_history_with_overweight`) instead of uniform lowercase `snake_case`.
   - **Categorical text casing & delimiters:** `CAEC` and `CALC` mixed lowercase `'no'` with title-cased `'Sometimes'`, `'Frequently'`, and `'Always'`. Binary attributes (`family_history_with_overweight`, `FAVC`, `SMOKE`, `SCC`) used lowercase `'yes'`/`'no'`, whereas `Gender` used `'Female'`/`'Male'`. Meanwhile, `MTRANS` and `NObeyesdad` contained raw underscores (`Public_Transportation`, `Obesity_Type_I`).
5. **Invalid Values & Synthetic Precision Artifacts:**
   - All numeric attributes fell within valid clinical/survey bounds (`Age` 14.0–61.0 yrs, `Height` 1.45–1.98 m, `Weight` 39.0–173.0 kg, `FCVC` 1.0–3.0, `NCP` 1.0–4.0, `CH2O` 1.0–3.0, `FAF` 0.0–3.0, `TUE` 0.0–2.0). No negative or impossible physical measurements were present.
   - Because 77% of the UCI dataset was generated with SMOTE, discrete ordinal variables (`Age`, `FCVC`, `NCP`, `CH2O`, `FAF`, `TUE`) contain continuous fractional values (e.g., `19.947192`, `2.385502`). These were documented as expected dataset characteristics rather than altered artificially.

---

## 5. Outlier Detection

Two complementary statistical methods were applied to the 8 numeric columns on the raw dataset (`n = 2,111`):

- **Interquartile Range (IQR):** Values outside $[Q_1 - 1.5 \times IQR,\; Q_3 + 1.5 \times IQR]$, where $IQR = Q_3 - Q_1$.
- **Z-Score:** Standardized distance $|z| > 3$ from the column mean.

| Column | $Q_1$ | $Q_3$ | IQR | Lower Bound | Upper Bound | IQR Outliers | Z-Score Outliers ($\lvert z \rvert > 3$) | Min | Max |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Age` | 19.9472 | 26.0000 | 6.0528 | 10.8680 | 35.0792 | **168** | **24** | 14.00 | 61.00 |
| `Height` | 1.6300 | 1.7685 | 0.1385 | 1.4223 | 1.9762 | **1** | **0** | 1.45 | 1.98 |
| `Weight` | 65.4733 | 107.4307 | 41.9573 | 2.5373 | 170.3667 | **1** | **1** | 39.00 | 173.00 |
| `FCVC` | 2.0000 | 3.0000 | 1.0000 | 0.5000 | 4.5000 | 0 | 0 | 1.00 | 3.00 |
| `NCP` | 2.6587 | 3.0000 | 0.3413 | 2.1468 | 3.5119 | **579** | **0** | 1.00 | 4.00 |
| `CH2O` | 1.5848 | 2.4774 | 0.8926 | 0.2459 | 3.8163 | 0 | 0 | 1.00 | 3.00 |
| `FAF` | 0.1245 | 1.6667 | 1.5422 | -2.1888 | 3.9799 | 0 | 0 | 0.00 | 3.00 |
| `TUE` | 0.0000 | 1.0000 | 1.0000 | -1.5000 | 2.5000 | 0 | 0 | 0.00 | 2.00 |

**Clinical Audit of Flagged Outliers:**
- **`Weight` (173.0 kg, row 344):** Male, Age 18, Height 1.87 m $\rightarrow$ BMI = 49.47, clinically consistent with `Obesity Type III`.
- **`Height` (1.98 m, row 349):** Male, Age 20, Weight 125.0 kg $\rightarrow$ BMI = 31.88, clinically consistent with `Obesity Type I`.
- **`Age` (up to 61.0 yrs, row 133):** Female, Height 1.65 m, Weight 66.0 kg $\rightarrow$ BMI = 24.24, clinically consistent with `Normal Weight`. The 168 IQR flags arise because the respondent pool is predominantly young adults ($Q_1 = 19.95$, $Q_3 = 26.00$).
- **`NCP` (579 IQR flags, 0 Z-score flags):** The majority of respondents reported 3 meals/day, compressing $IQR$ to `0.3413` and flagging valid 1, 2, or 4 meal responses.

**Decision:** All flagged records are genuine, biologically valid survey entries and were **retained** rather than deleted.

---

## 6. Data Cleaning Methodology

All cleaning transformations were applied strictly to an in-memory copy (`clean_df = df.copy()`) so `data/raw/original_dataset.csv` remains completely untouched:

1. **Duplicate Removal:** Removed 24 exact duplicate rows (`drop_duplicates()`), reducing records from 2,111 to 2,087.
2. **Column Name Standardization:** Stripped whitespace, replaced spaces with underscores, and converted all 17 headers to lowercase `snake_case`.
3. **Text Formatting Correction:**
   - Stripped leading/trailing spaces and collapsed repeated whitespace across all 9 text columns.
   - Standardized binary columns (`family_history_with_overweight`, `favc`, `smoke`, `scc`) to Title Case (`Yes`/`No`).
   - Normalized `'no'` $\rightarrow$ `'No'` in `caec` and `calc` for consistent Title Case across all frequency categories (`No`, `Sometimes`, `Frequently`, `Always`).
   - Replaced raw underscores with spaces in `mtrans` and `nobeyesdad` (e.g., `Public Transportation`, `Obesity Type I`).
4. **Numerical Missing-Value Imputation:** Defensive median imputation implemented across numeric columns (0 nulls observed; preserves outlier resistance).
5. **Categorical Missing-Value Imputation:** Defensive mode imputation implemented across categorical columns (0 nulls observed).
6. **Documented Handling of Invalid Records & Outliers:** Range validation confirmed zero out-of-range measurements; clinical BMI checks confirmed all statistical outliers were valid survey responses and retained them.

---

## 7. Before-and-After Comparison

### Data Quality Profile Comparison

| Metric | Before Cleaning | After Cleaning | Improvement |
| :--- | :---: | :---: | :--- |
| **Total Rows** | 2,111 | 2,087 | 24 duplicate rows removed (-1.14%) |
| **Columns** | 17 | 17 | 100% standardized to `snake_case` |
| **Missing Values** | 0 | 0 | Verified complete (0.00% missing) |
| **Duplicate Rows** | 24 | 0 | **100% eliminated** |
| **Numeric Columns** | 8 | 8 | Validated within domain ranges |
| **Categorical Columns** | 9 | 9 | Standardized casing & label formatting |

### Numerical Distribution Summary (Before vs After)

| Attribute | Raw Mean (SD) | Cleaned Mean (SD) | Raw Median | Cleaned Median | Min / Max |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `age` | 24.3126 (6.3460) | 24.3531 (6.3688) | 22.7779 | 22.8476 | 14.00 / 61.00 |
| `height` | 1.7017 (0.0933) | 1.7027 (0.0932) | 1.7005 | 1.7016 | 1.45 / 1.98 |
| `weight` | 86.5861 (26.1912) | 86.8587 (26.1908) | 83.0000 | 83.1011 | 39.00 / 173.00 |
| `fcvc` | 2.4190 (0.5339) | 2.4215 (0.5347) | 2.3855 | 2.3963 | 1.00 / 3.00 |
| `ncp` | 2.6856 (0.7780) | 2.7012 (0.7646) | 3.0000 | 3.0000 | 1.00 / 4.00 |
| `ch2o` | 2.0080 (0.6130) | 2.0047 (0.6083) | 2.0000 | 2.0000 | 1.00 / 3.00 |
| `faf` | 1.0103 (0.8506) | 1.0128 (0.8535) | 1.0000 | 1.0000 | 0.00 / 3.00 |
| `tue` | 0.6579 (0.6089) | 0.6630 (0.6082) | 0.6254 | 0.6309 | 0.00 / 2.00 |

Removing the 24 exact duplicate rows shifted means and medians minimally (e.g., `weight` mean `86.59` $\rightarrow$ `86.86` kg), demonstrating that deduplication removed sampling redundancy without distorting underlying population distributions.

---

## 8. Visualizations

1. **Missing Values Bar Chart (`../charts/missing_values.png`)** — Confirms 2,111 non-null values across all 17 columns in the raw dataset.
   ![Missing Values Analysis](../charts/missing_values.png)
2. **Missing Value Matrix (`../charts/missing_matrix.png`)** — Visual sparsity matrix confirming zero gaps across all records.
   ![Dataset Missing Value Matrix](../charts/missing_matrix.png)
3. **Before vs After Missing Values (`../charts/before_after_missing.png`)** — Compares per-column missingness before and after cleaning.
   ![Missing Values Before and After Cleaning](../charts/before_after_missing.png)
4. **Before vs After Quality Metrics (`../charts/before_after_quality.png`)** — Highlights elimination of all 24 duplicate rows, 4 inconsistent categorical text columns, and 16 non-snake-case column names.
   ![Data Quality Issues Before vs After Cleaning](../charts/before_after_quality.png)
5. **Outlier Detection Boxplots (`../charts/outlier_Age.png`, `outlier_Weight.png`, `outlier_Height.png`, `outlier_NCP.png`, `outlier_FCVC.png`, `outlier_CH2O.png`, `outlier_FAF.png`, `outlier_TUE.png`)** — Boxplots illustrating IQR whiskers and flagged high-end values for Age, Weight, Height, and NCP.
   ![Outlier Detection: Age](../charts/outlier_Age.png)
   ![Outlier Detection: Weight](../charts/outlier_Weight.png)
6. **Numerical Distribution Comparison (`../charts/distribution_comparison.png`)** — Overlaid KDE curves for `Age`, `Height`, `Weight`, and `NCP` confirming distribution stability after deduplication.
   ![Numerical Distributions Before and After Cleaning](../charts/distribution_comparison.png)

---

## 9. Data Quality Findings

- **Exact Duplicates Eliminated:** Removing 24 duplicate records eliminated 100% of row-level redundancy (0 duplicates remaining in `cleaned_dataset.csv`).
- **Schema & Categorical Standardization:** All 17 column headers follow `snake_case`, and all 9 categorical columns follow consistent Title Case without mixed `'no'`/`'Sometimes'` capitalization or raw underscores.
- **Distribution Preservation:** Overlapping KDE curves and near-identical summary statistics confirm that cleaning preserved the clinical and demographic structure of the survey.
- **Remaining Limitations:**
  - *SMOTE Continuous Artifacts:* 77% of records were synthetically oversampled, leaving decimal values in ordinal survey ratings (`fcvc`, `ncp`, `ch2o`, `faf`, `tue`) and `age`. Downstream modeling requiring integer Likert levels should explicitly round these fields if discrete bins are required.
  - *Age Skew:* Most participants are aged 18–26, meaning older adults (>35) appear statistically infrequent under IQR bounds even though they represent valid demographics.

---

## 10. Conclusion

This project demonstrates a complete, reproducible Python workflow for healthcare and survey data quality auditing. Using `Healthcare_Data_Cleaning_Audit.ipynb` and the standalone automated script `cleaning_script.py`, the raw UCI Obesity survey dataset (2,111 rows, 17 columns) was profiled, checked for missingness, duplicates, formatting errors, and IQR/Z-score outliers, and transformed into a clean, standardized output (`data/cleaned/cleaned_dataset.csv`, 2,087 unique rows, 17 columns) while keeping `data/raw/original_dataset.csv` completely intact for traceability.

---

## 11. Recommendations

1. **Maintain Consistent Data-Entry Formats:** Enforce controlled vocabularies (Title Case dropdown options) and unique submission constraints at survey intake to prevent duplicate entries and mixed-case labels.
2. **Perform Regular Automated Data Quality Checks:** Integrate `cleaning_script.py` into data ingestion pipelines before exploratory analysis or model training.
3. **Validate Numerical & Categorical Values Against Domain Rules:** Combine statistical checks (IQR / Z-score) with domain rules (such as BMI consistency) rather than deleting high values blindly.
4. **Document All Data Transformations:** Record synthetic-data artifacts (e.g., SMOTE fractional scores) and imputation strategies in audit reports.
5. **Preserve Original Datasets for Auditing:** Never overwrite raw source files; always output cleaned data to a separate versioned directory.
