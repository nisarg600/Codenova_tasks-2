# Codenova Tasks — Healthcare / Survey Data Cleaning & Audit

This repository contains the **Healthcare / Survey Data Cleaning & Audit** project built on the UCI Machine Learning Repository *Estimation of Obesity Levels Based on Eating Habits and Physical Condition* survey dataset.

## Project Directory

All project files live inside [`Healthcare_Data_Cleaning_Audit/`](Healthcare_Data_Cleaning_Audit/):

- **Raw Dataset (Untouched):** [`data/raw/original_dataset.csv`](Healthcare_Data_Cleaning_Audit/data/raw/original_dataset.csv) (2,111 rows × 17 columns)
- **Cleaned Dataset:** [`data/cleaned/cleaned_dataset.csv`](Healthcare_Data_Cleaning_Audit/data/cleaned/cleaned_dataset.csv) (2,087 unique rows × 17 columns)
- **Jupyter Notebook:** [`notebooks/Healthcare_Data_Cleaning_Audit.ipynb`](Healthcare_Data_Cleaning_Audit/notebooks/Healthcare_Data_Cleaning_Audit.ipynb)
- **Automated Cleaning Script:** [`cleaning_script.py`](Healthcare_Data_Cleaning_Audit/cleaning_script.py)
- **Audit Reports:**
  - Markdown: [`reports/Data_Quality_Audit_Report.md`](Healthcare_Data_Cleaning_Audit/reports/Data_Quality_Audit_Report.md)
  - PDF: [`reports/Data_Quality_Audit_Report.pdf`](Healthcare_Data_Cleaning_Audit/reports/Data_Quality_Audit_Report.pdf)
- **Visualizations:** [`charts/`](Healthcare_Data_Cleaning_Audit/charts/)
- **Dependencies:** [`requirements.txt`](Healthcare_Data_Cleaning_Audit/requirements.txt)

## Quick Start

```bash
cd Healthcare_Data_Cleaning_Audit
pip install -r requirements.txt
python cleaning_script.py
```

To open the interactive notebook:

```bash
jupyter notebook notebooks/Healthcare_Data_Cleaning_Audit.ipynb
```

## Before-and-After Audit Summary

| Metric | Before Cleaning | After Cleaning |
| :--- | :---: | :---: |
| **Total Rows** | 2,111 | 2,087 |
| **Columns** | 17 | 17 |
| **Missing Values** | 0 | 0 |
| **Duplicate Rows** | 24 | 0 |
| **Non-Standard Column Names** | 16 | 0 |
| **Inconsistent Text Formats** | 4 categorical groups | 0 |

![Before vs After Data Quality](Healthcare_Data_Cleaning_Audit/charts/before_after_quality.png)
