# Healthcare & Survey Data Cleaning & Quality Audit

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-3.1-150458?logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-0.13-4C72B0)
![Dataset](https://img.shields.io/badge/Dataset-UCI%20ID%20544-005A9C)
![Status](https://img.shields.io/badge/Audit-Verified-2EA44F)

**Author:** Nisarg Pawar  

A reproducible, end-to-end **data quality inspection, statistical outlier auditing, standardization, and before-and-after verification pipeline** built on the UCI Machine Learning Repository *Estimation of Obesity Levels Based on Eating Habits and Physical Condition* survey dataset (2,111 records, 17 attributes).

---

## Executive Summary

Raw healthcare and lifestyle survey datasets frequently suffer from duplicate submissions, inconsistent categorical formatting, non-standard schema naming, and extreme values that require clinical validation before modeling. This project establishes an auditable workflow that:

- **Preserves Raw Data Integrity:** Keeps [`original_dataset.csv`](Healthcare_Data_Cleaning_Audit/data/raw/original_dataset.csv) completely untouched and writes all standardized outputs to [`cleaned_dataset.csv`](Healthcare_Data_Cleaning_Audit/data/cleaned/cleaned_dataset.csv).
- **Eliminates Redundancy & Formatting Drift:** Removes 24 exact duplicate submissions (`2,111 → 2,087` records), converts all 17 headers to `snake_case`, normalizes mixed categorical casing (`'no' → 'No'`, `'yes' → 'Yes'`), and replaces raw underscores in category labels.
- **Audits Outliers Clinically Rather Than Deleting Blindly:** Applies both **IQR ($1.5 \times \text{IQR}$)** and **Z-score ($|z| > 3$)** methods across all 8 numerical attributes and verifies extreme observations via BMI consistency checks.
- **Delivers Reproducible Artifacts:** Provides an executed [Jupyter Notebook](Healthcare_Data_Cleaning_Audit/notebooks/Healthcare_Data_Cleaning_Audit.ipynb), a standalone CLI script ([`cleaning_script.py`](Healthcare_Data_Cleaning_Audit/cleaning_script.py)), 13 publication-grade charts, and formal audit reports in both [Markdown](Healthcare_Data_Cleaning_Audit/reports/Data_Quality_Audit_Report.md) and [PDF](Healthcare_Data_Cleaning_Audit/reports/Data_Quality_Audit_Report.pdf).

---

## Before-and-After Audit Results

| Quality Metric | Before Cleaning | After Cleaning | Audit Outcome |
| :--- | :---: | :---: | :--- |
| **Total Records** | 2,111 | 2,087 | 24 exact duplicate rows removed (-1.14%) |
| **Attributes (Columns)** | 17 | 17 | 100% standardized to lowercase `snake_case` |
| **Missing Values** | 0 | 0 | Verified complete (`0.00%` missing across 35,479 cleaned cells) |
| **Duplicate Rows** | 24 | 0 | **100% eliminated** |
| **Numeric / Categorical Columns** | 8 / 9 | 8 / 9 | Verified types & domain bounds |
| **Inconsistent Categorical Groups** | 4 | 0 | Normalized Title Case & space-separated labels |

### Outlier Audit Summary (Raw Dataset, $n = 2,111$)

| Feature | IQR Outliers | Z-Score ($\lvert z \rvert > 3$) | Observed Range | Clinical Verification Decision |
| :--- | :---: | :---: | :---: | :--- |
| `age` | 168 | 24 | `14.00 – 61.00` yrs | Valid adult respondents (`Q1 = 19.95`, `Q3 = 26.00`) — **Retained** |
| `height` | 1 | 0 | `1.45 – 1.98` m | `1.98 m` @ `125 kg` (BMI `31.88`, `Obesity Type I`) — **Retained** |
| `weight` | 1 | 1 | `39.00 – 173.00` kg | `173.0 kg` @ `1.87 m` (BMI `49.47`, `Obesity Type III`) — **Retained** |
| `ncp` | 579 | 0 | `1.00 – 4.00` meals/day | Narrow `IQR = 0.3413` centered at `3.0` meals/day — **Retained** |
| `fcvc`, `ch2o`, `faf`, `tue` | 0 | 0 | Within survey bounds | No outliers detected |

---

## Visual Highlights

| Data Quality Improvements | Numerical Distribution Stability |
| :---: | :---: |
| ![Before vs After Data Quality](Healthcare_Data_Cleaning_Audit/charts/before_after_quality.png) | ![Distribution Comparison](Healthcare_Data_Cleaning_Audit/charts/distribution_comparison.png) |

---

## Repository Structure

```text
Codenova_tasks-2/
├── README.md                                              # Repository overview & quickstart
└── Healthcare_Data_Cleaning_Audit/
    ├── data/
    │   ├── raw/
    │   │   └── original_dataset.csv                       # Untouched UCI source data (2,111 × 17)
    │   └── cleaned/
    │       └── cleaned_dataset.csv                        # Standardized & deduplicated output (2,087 × 17)
    ├── notebooks/
    │   └── Healthcare_Data_Cleaning_Audit.ipynb           # Fully executed interactive audit notebook
    ├── reports/
    │   ├── Data_Quality_Audit_Report.md                   # 11-section Markdown audit report
    │   └── Data_Quality_Audit_Report.pdf                  # Formatted PDF audit report with charts
    ├── charts/                                            # 13 exported 300-DPI PNG visualizations
    ├── cleaning_script.py                                 # Standalone reproducible cleaning pipeline
    ├── requirements.txt                                   # Python dependencies
    └── README.md                                          # Project-level documentation
```

---

## Quickstart

### 1. Install Dependencies

```bash
cd Healthcare_Data_Cleaning_Audit
pip install -r requirements.txt
```

### 2. Run the Automated Cleaning Pipeline

```bash
python cleaning_script.py
```

Reads `data/raw/original_dataset.csv` in read-only mode, applies schema standardization, deduplication, categorical formatting, defensive median/mode imputation, and domain checks, and outputs `data/cleaned/cleaned_dataset.csv` alongside a console audit summary.

### 3. Open the Interactive Notebook

```bash
jupyter notebook notebooks/Healthcare_Data_Cleaning_Audit.ipynb
```

---

## Key Deliverables

- **Audit Report (PDF):** [`Data_Quality_Audit_Report.pdf`](Healthcare_Data_Cleaning_Audit/reports/Data_Quality_Audit_Report.pdf)
- **Audit Report (Markdown):** [`Data_Quality_Audit_Report.md`](Healthcare_Data_Cleaning_Audit/reports/Data_Quality_Audit_Report.md)
- **Interactive Notebook:** [`Healthcare_Data_Cleaning_Audit.ipynb`](Healthcare_Data_Cleaning_Audit/notebooks/Healthcare_Data_Cleaning_Audit.ipynb)
- **CLI Pipeline:** [`cleaning_script.py`](Healthcare_Data_Cleaning_Audit/cleaning_script.py)
- **Cleaned Dataset:** [`cleaned_dataset.csv`](Healthcare_Data_Cleaning_Audit/data/cleaned/cleaned_dataset.csv)
