# Healthcare / Survey Data Cleaning & Audit

**Author:** Nisarg Pawar

A complete, reproducible Python data quality inspection, cleaning, outlier detection, and before-and-after auditing pipeline built on the UCI **Estimation of Obesity Levels Based on Eating Habits and Physical Condition** survey dataset.

## Project Structure

```text
Healthcare_Data_Cleaning_Audit/
├── data/
│   ├── raw/
│   │   └── original_dataset.csv          # Untouched raw UCI survey dataset (2,111 x 17)
│   └── cleaned/
│       └── cleaned_dataset.csv           # Cleaned & standardized output (2,087 x 17)
├── notebooks/
│   └── Healthcare_Data_Cleaning_Audit.ipynb  # Interactive audit, charts & analysis
├── reports/
│   ├── Data_Quality_Audit_Report.md      # Detailed Markdown audit report
│   └── Data_Quality_Audit_Report.pdf     # Formatted PDF audit report with charts
├── charts/                               # Exported PNG visualizations (300 DPI)
├── cleaning_script.py                    # Reproducible CLI cleaning pipeline
├── requirements.txt                      # Python package dependencies
└── README.md
```

## Setup & Installation

```bash
pip install -r requirements.txt
```

## Usage

### 1. Run the Automated Cleaning Script

```bash
python cleaning_script.py
```

This reads `data/raw/original_dataset.csv` (never modifying it), runs deduplication, column/text standardization, defensive median/mode imputation, domain validation, and outlier summary checks, and outputs `data/cleaned/cleaned_dataset.csv`.

### 2. Explore or Re-run the Jupyter Notebook

```bash
jupyter notebook notebooks/Healthcare_Data_Cleaning_Audit.ipynb
```

## Key Audit Findings

| Metric | Before Cleaning | After Cleaning |
| :--- | :---: | :---: |
| **Total Rows** | 2,111 | 2,087 |
| **Columns** | 17 | 17 |
| **Missing Values** | 0 | 0 |
| **Duplicate Rows** | 24 | 0 |
| **Non-Standard Column Names** | 16 | 0 |
| **Inconsistent Text Formats** | 4 categorical groups | 0 |

- **Outliers:** IQR and Z-score ($|z| > 3$) checks flagged valid clinical extremes (e.g., `Weight` = 173.0 kg, BMI 49.47, `Obesity Type III`; `Height` = 1.98 m, BMI 31.88, `Obesity Type I`; `Age` = 61.0 yrs). All flagged values were verified and retained.
