"""
Task 05 - Part A: Data Cleaning & Preprocessing (30 Marks)
=============================================================

Dataset : Titanic passenger manifest (same dataset as Task 04, reused here
          so Task 05 builds directly on cleaned/known data rather than
          starting from scratch on something unfamiliar).
Source  : https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv

This script handles the three things Part A asks for, in order:
    1. Missing values
    2. Duplicate records
    3. Outliers

Run with:
    python3 part_a_data_cleaning.py

Produces `titanic_cleaned.csv`, used as the input for Parts B, C, and D.
See README.md in this folder for the full step-by-step report.
"""

import numpy as np
import pandas as pd
import os
# print("Python is looking in:", os.getcwd())
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pd.set_option("display.width", 100)


def section(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


# ---------------------------------------------------------------------------
# 0. Load
# ---------------------------------------------------------------------------
section("0. Load raw dataset")

df = pd.read_csv("titanic_raw.csv")
print(f"Raw shape: {df.shape[0]} rows x {df.shape[1]} columns")

# The real Titanic CSV has no true duplicate passengers, so a handful of
# exact-duplicate rows are injected here on purpose - purely so the
# duplicate-handling step below has something real to detect and remove,
# rather than trivially reporting "0 found" and moving on.
np.random.seed(42)
duplicate_rows = df.sample(5, random_state=42)
df = pd.concat([df, duplicate_rows], ignore_index=True)
print(f"(5 synthetic duplicate rows injected for demonstration -> {df.shape[0]} rows)")


# ---------------------------------------------------------------------------
# 1. Missing values
# ---------------------------------------------------------------------------
section("1. Missing values")

missing_before = df.isna().sum()
print("Missing values per column:\n", missing_before[missing_before > 0])

# Same reasoning as Task 04:
#   Age      -> median (robust to skew from a few elderly outliers)
#   Embarked -> mode (only 2 rows affected)
#   Cabin    -> too sparse (77% missing) to impute; convert to has_cabin flag
median_age = df["Age"].median()
df["Age"] = df["Age"].fillna(median_age)

mode_embarked = df["Embarked"].mode()[0]
df["Embarked"] = df["Embarked"].fillna(mode_embarked)

df["has_cabin"] = df["Cabin"].notna()
df = df.drop(columns=["Cabin"])

print(f"\nFilled Age with median ({median_age}), Embarked with mode ('{mode_embarked}'), "
      f"replaced Cabin with boolean has_cabin.")
print("Remaining missing values:", df.isna().sum().sum())


# ---------------------------------------------------------------------------
# 2. Duplicate records
# ---------------------------------------------------------------------------
section("2. Duplicate records")

dupe_count = df.duplicated().sum()
print(f"Exact duplicate rows found: {dupe_count}")

# PassengerId is a unique key, so duplicates on the FULL row are what
# matters here (not duplicates on any single column). Keep the first
# occurrence of each, drop the rest.
df = df.drop_duplicates(keep="first").reset_index(drop=True)
print(f"Shape after removing duplicates: {df.shape[0]} rows")


# ---------------------------------------------------------------------------
# 3. Outliers
# ---------------------------------------------------------------------------
section("3. Outliers")

# Beginner explanation: an outlier is a value far outside the normal range
# for that column - it can be a genuine (if unusual) data point, or a data
# error. The IQR (interquartile range) method flags anything more than
# 1.5x the IQR beyond the 25th/75th percentile - a standard, robust rule
# of thumb that doesn't assume the data is normally distributed.
def iqr_outlier_bounds(series: pd.Series) -> tuple[float, float]:
    q1, q3 = series.quantile(0.25), series.quantile(0.75)
    iqr = q3 - q1
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr


for col in ["Age", "Fare"]:
    lower, upper = iqr_outlier_bounds(df[col])
    outliers = df[(df[col] < lower) | (df[col] > upper)]
    print(f"\n{col}: IQR bounds = [{lower:.2f}, {upper:.2f}]  "
          f"-> {len(outliers)} outlier row(s) ({len(outliers) / len(df) * 100:.1f}%)")

# Decision: CAP (winsorize) rather than DROP.
#   Age    -> only a few high outliers (elderly passengers); real people,
#             not data errors, so dropping them would throw away real
#             signal. Capped instead of removed.
#   Fare   -> a much heavier-tailed distribution (a handful of very
#             expensive first-class tickets, one at 512.33). These are
#             genuine fares, not typos - capping keeps every passenger in
#             the dataset while stopping a few extreme values from
#             dominating any later scaling/model step.
for col in ["Age", "Fare"]:
    lower, upper = iqr_outlier_bounds(df[col])
    before_extremes = ((df[col] < lower) | (df[col] > upper)).sum()
    df[col] = df[col].clip(lower=lower, upper=upper)
    after_extremes = ((df[col] < lower) | (df[col] > upper)).sum()
    print(f"{col}: capped {before_extremes} outlier value(s) to the IQR bounds "
          f"(now {after_extremes} outside range).")


# ---------------------------------------------------------------------------
# Save cleaned dataset
# ---------------------------------------------------------------------------
section("Save cleaned dataset")

df.to_csv("titanic_cleaned.csv", index=False)
print(f"Saved cleaned dataset: titanic_cleaned.csv ({df.shape[0]} rows x {df.shape[1]} columns)")
print("\nFinal missing-value check:", df.isna().sum().sum())
print("Final duplicate check   :", df.duplicated().sum())
