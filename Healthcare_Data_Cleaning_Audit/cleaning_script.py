"""Automated data cleaning and quality audit script for the Healthcare / Survey dataset.

Author: Nisarg Pawar

Reads the untouched raw dataset from data/raw/original_dataset.csv, applies
reproducible standardization, deduplication, text normalization, missing-value
imputation, and domain validation checks, and saves the cleaned dataset to
data/cleaned/cleaned_dataset.csv.
"""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats


BASE = Path(__file__).resolve().parent
RAW_FILE = BASE / "data" / "raw" / "original_dataset.csv"
OUTPUT_FOLDER = BASE / "data" / "cleaned"
CLEAN_FILE = OUTPUT_FOLDER / "cleaned_dataset.csv"


def data_profile(data: pd.DataFrame, name: str) -> dict:
    """Return a summary dictionary of key data quality metrics."""
    num_cols = data.select_dtypes(include=np.number).columns
    cat_cols = data.select_dtypes(exclude=np.number).columns
    return {
        "Dataset": name,
        "Rows": int(len(data)),
        "Columns": int(len(data.columns)),
        "Missing Values": int(data.isnull().sum().sum()),
        "Duplicate Rows": int(data.duplicated().sum()),
        "Numeric Columns": int(len(num_cols)),
        "Categorical Columns": int(len(cat_cols)),
    }


def detect_outliers(data: pd.DataFrame) -> pd.DataFrame:
    """Detect statistical outliers using IQR (1.5x) and Z-score (|z| > 3)."""
    records = []
    for col in data.select_dtypes(include=np.number).columns:
        series = data[col].dropna()
        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        iqr_count = int(((series < lower) | (series > upper)).sum())
        z_scores = np.abs(stats.zscore(series))
        z_count = int((z_scores > 3).sum())
        records.append(
            {
                "Column": col,
                "Q1": round(float(q1), 4),
                "Q3": round(float(q3), 4),
                "IQR": round(float(iqr), 4),
                "Lower_Bound": round(float(lower), 4),
                "Upper_Bound": round(float(upper), 4),
                "IQR_Outliers": iqr_count,
                "Z_Score_Outliers": z_count,
                "Min": round(float(series.min()), 4),
                "Max": round(float(series.max()), 4),
            }
        )
    return pd.DataFrame(records)


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Apply reproducible cleaning and standardization to a copy of the raw dataframe."""
    clean_df = df.copy()

    # 1. Standardize column names to lowercase snake_case
    clean_df.columns = (
        clean_df.columns
        .str.strip()
        .str.replace(" ", "_", regex=False)
        .str.lower()
    )

    # 2. Remove exact duplicate rows
    clean_df = clean_df.drop_duplicates().reset_index(drop=True)

    # 3. Clean whitespace and standardize formatting in text/categorical columns
    text_columns = clean_df.select_dtypes(include=["object", "string"]).columns
    for col in text_columns:
        clean_df[col] = (
            clean_df[col]
            .astype("string")
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
        )

    # Normalize binary/frequency text casing and remove underscores in category labels
    yes_no_cols = ["family_history_with_overweight", "favc", "smoke", "scc"]
    for col in yes_no_cols:
        if col in clean_df.columns:
            clean_df[col] = clean_df[col].str.title()

    for col in ["caec", "calc"]:
        if col in clean_df.columns:
            clean_df[col] = clean_df[col].replace({"no": "No"}).str.title()

    for col in ["mtrans", "nobeyesdad"]:
        if col in clean_df.columns:
            clean_df[col] = clean_df[col].str.replace("_", " ", regex=False)

    # 4. Handle missing numerical values using median (robust to outliers)
    numeric_columns = clean_df.select_dtypes(include=np.number).columns
    for col in numeric_columns:
        if clean_df[col].isnull().any():
            clean_df[col] = clean_df[col].fillna(clean_df[col].median())

    # 5. Handle missing categorical values using mode
    categorical_columns = clean_df.select_dtypes(include=["object", "string"]).columns
    for col in categorical_columns:
        if clean_df[col].isnull().any():
            clean_df[col] = clean_df[col].fillna(clean_df[col].mode()[0])

    # 6. Domain range validation (flagging only; valid survey extremes are retained)
    domain_bounds = {
        "age": (1, 120),
        "height": (0.5, 2.5),
        "weight": (10.0, 350.0),
        "fcvc": (1.0, 3.0),
        "ncp": (1.0, 4.0),
        "ch2o": (1.0, 3.0),
        "faf": (0.0, 3.0),
        "tue": (0.0, 2.0),
    }
    for col, (low, high) in domain_bounds.items():
        if col in clean_df.columns:
            invalid_count = int(((clean_df[col] < low) | (clean_df[col] > high)).sum())
            if invalid_count > 0:
                print(f"[WARNING] {col}: {invalid_count} out-of-range values detected.")

    return clean_df


def main() -> None:
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(RAW_FILE)
    clean_df = clean_dataset(df)
    clean_df.to_csv(CLEAN_FILE, index=False)

    before = data_profile(df, "Before Cleaning")
    after = data_profile(clean_df, "After Cleaning")
    comparison = pd.DataFrame([before, after])

    print("Cleaned dataset saved successfully to:", CLEAN_FILE)
    print("\n--- Before vs After Data Quality Summary ---")
    print(comparison.to_string(index=False))

    print("\n--- Outlier Detection Summary (Raw Dataset) ---")
    print(detect_outliers(df).to_string(index=False))


if __name__ == "__main__":
    main()
