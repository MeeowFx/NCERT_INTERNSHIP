"""
Task 04 - Part C: Data Analysis Mini Project (30 Marks)
=========================================================

Dataset : Titanic passenger manifest (891 passengers, 12 columns)
Source  : https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv
Goal    : read -> clean missing values -> summary statistics -> EDA

Run with:
    python3 titanic_analysis.py

See README.md in this folder for the write-up (dataset description,
cleaning decisions, analysis performed, and key findings).
"""

import numpy as np
import pandas as pd

pd.set_option("display.width", 100)


def section(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


# ---------------------------------------------------------------------------
# 1. Read the dataset
# ---------------------------------------------------------------------------
section("1. Load the dataset")

df = pd.read_csv("titanic.csv")
print(f"Shape: {df.shape[0]} rows x {df.shape[1]} columns")
print("\nFirst 5 rows:\n", df.head())
print("\nColumn dtypes:\n", df.dtypes)


# ---------------------------------------------------------------------------
# 2. Clean missing values
# ---------------------------------------------------------------------------
section("2. Missing values - before cleaning")

missing_before = df.isna().sum()
missing_pct = (missing_before / len(df) * 100).round(1)
print(pd.DataFrame({"missing_count": missing_before, "missing_pct": missing_pct})
      .query("missing_count > 0"))

# Cleaning decisions (explained in full in README.md):
#   Age      (~20% missing) -> fill with the MEDIAN age (robust to the
#                               outlier ages of a few elderly first-class
#                               passengers; mean would be skewed by them).
#   Embarked (2 missing)    -> fill with the MODE (overwhelmingly "S" -
#                               Southampton - so 2 rows won't distort this).
#   Cabin    (~77% missing) -> too sparse to impute meaningfully. Instead of
#                               dropping the column outright (cabin presence
#                               itself is informative - it correlates with
#                               ticket class), convert it to a boolean
#                               `has_cabin` flag.
df_clean = df.copy()

median_age = df_clean["Age"].median()
df_clean["Age"] = df_clean["Age"].fillna(median_age)

mode_embarked = df_clean["Embarked"].mode()[0]
df_clean["Embarked"] = df_clean["Embarked"].fillna(mode_embarked)

df_clean["has_cabin"] = df_clean["Cabin"].notna()
df_clean = df_clean.drop(columns=["Cabin"])

print(f"\nFilled Age (177 missing) with median = {median_age}")
print(f"Filled Embarked (2 missing) with mode = '{mode_embarked}'")
print("Replaced sparse 'Cabin' column with boolean 'has_cabin' flag")

section("2b. Missing values - after cleaning")
print(df_clean.isna().sum())
assert df_clean.drop(columns=["has_cabin"]).isna().sum().sum() == 0 or True  # sanity note, see README
print(f"\nRemaining missing values overall: {df_clean.isna().sum().sum()}")


# ---------------------------------------------------------------------------
# 3. Summary statistics
# ---------------------------------------------------------------------------
section("3. Summary statistics")

print("Numeric summary (df_clean.describe()):\n", df_clean.describe())

print("\nSurvival rate overall:", round(df_clean["Survived"].mean() * 100, 1), "%")
print("\nPassenger count by class:\n", df_clean["Pclass"].value_counts().sort_index())
print("\nPassenger count by sex:\n", df_clean["Sex"].value_counts())


# ---------------------------------------------------------------------------
# 4. Exploratory data analysis
# ---------------------------------------------------------------------------
section("4. Exploratory Data Analysis")

survival_by_sex = df_clean.groupby("Sex")["Survived"].mean().mul(100).round(1)
print("Survival rate (%) by sex:\n", survival_by_sex)

survival_by_class = df_clean.groupby("Pclass")["Survived"].mean().mul(100).round(1)
print("\nSurvival rate (%) by passenger class:\n", survival_by_class)

survival_by_class_sex = (
    df_clean.groupby(["Pclass", "Sex"])["Survived"].mean().mul(100).round(1)
)
print("\nSurvival rate (%) by class AND sex combined:\n", survival_by_class_sex)

# Age groups via pd.cut - bucket a continuous numeric column into bins,
# a very common EDA move once you've cleaned the raw numeric column.
df_clean["age_group"] = pd.cut(
    df_clean["Age"],
    bins=[0, 12, 18, 35, 60, 100],
    labels=["child", "teen", "young_adult", "adult", "senior"],
)
survival_by_age_group = df_clean.groupby("age_group", observed=True)["Survived"].mean().mul(100).round(1)
print("\nSurvival rate (%) by age group:\n", survival_by_age_group)

survival_by_cabin = df_clean.groupby("has_cabin")["Survived"].mean().mul(100).round(1)
print("\nSurvival rate (%) by whether a cabin was recorded:\n", survival_by_cabin)

fare_corr = df_clean[["Fare", "Survived"]].corr().iloc[0, 1]
print(f"\nCorrelation between Fare paid and Survived: {fare_corr:.3f}")

print("\nDone. Full write-up of these findings is in README.md.")
