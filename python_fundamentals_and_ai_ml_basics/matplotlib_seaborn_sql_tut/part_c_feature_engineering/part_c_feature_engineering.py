"""
Task 05 - Part C: Feature Engineering (20 Marks)
===================================================

1. Identify categorical features
2. One-Hot Encoding and Label Encoding
3. Normalization / Standardization + why it matters

Run with:
    python3 part_c_feature_engineering.py
"""

import pandas as pd
from sklearn.preprocessing import LabelEncoder, MinMaxScaler, StandardScaler

pd.set_option("display.width", 100)


def section(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


df = pd.read_csv("titanic_cleaned.csv")


# ---------------------------------------------------------------------------
# 1. Identify categorical features
# ---------------------------------------------------------------------------
section("1. Identify categorical features")

# Beginner note: "categorical" means the column holds a fixed set of
# labels/groups rather than a continuous measurement. Two kinds show up
# here: columns that are ALREADY text (dtype object/str - pandas detects
# these automatically), and columns that are numeric but really encode a
# category (Pclass is 1/2/3, but "3" isn't twice "1.5x" the way a
# measurement would be - it's a label that happens to be a number).
text_categoricals = df.select_dtypes(include=["object", "string"]).columns.tolist()
print("Text categorical columns (dtype object/string):", text_categoricals)

# Name and Ticket are technically text but are near-unique identifiers,
# not real categories (887+ distinct values) - not useful to encode as-is.
print("  -> Name/Ticket are unique identifiers, not real categories - excluded below.")

numeric_but_categorical = ["Pclass", "has_cabin"]
print("Numeric columns that are really categorical:", numeric_but_categorical)

categorical_cols = ["Sex", "Embarked", "Pclass"]
print(f"\nColumns selected for encoding: {categorical_cols}")
for col in categorical_cols:
    print(f"  {col:<10}: {sorted(df[col].unique().tolist(), key=str)}")


# ---------------------------------------------------------------------------
# 2. One-Hot Encoding and Label Encoding
# ---------------------------------------------------------------------------
section("2a. One-Hot Encoding")

# One-hot: turns a category into one 0/1 column PER possible value. Used
# for NOMINAL categories - ones with no inherent order (Sex: male/female,
# Embarked: C/Q/S - "S" isn't "greater than" "C"). Prevents a model from
# wrongly assuming a numeric ordering exists between categories.
one_hot = pd.get_dummies(df[["Sex", "Embarked"]], prefix=["Sex", "Embarked"], drop_first=True)
print("One-hot encoded Sex + Embarked (drop_first=True avoids redundant columns):")
print(one_hot.head())
print(f"\n(drop_first drops one column per feature since, e.g., Sex_male=0 already "
f"implies 'female' - keeping both would be redundant.)")

section("2b. Label Encoding")

# Label encoding: turns each category into a single integer (0, 1, 2, ...).
# Appropriate for ORDINAL categories - ones with a real, meaningful order.
# Pclass (1st/2nd/3rd) already IS ordered, so label encoding fits it well;
# using one-hot on Sex/Embarked instead of label encoding avoids implying
# a false order like "female(0) < male(1)".
label_encoder = LabelEncoder()
df["Pclass_encoded"] = label_encoder.fit_transform(df["Pclass"])
print("Pclass -> Pclass_encoded mapping:")
for original, encoded in zip(label_encoder.classes_, range(len(label_encoder.classes_))):
    print(f"   {original} -> {encoded}")
print(df[["Pclass", "Pclass_encoded"]].drop_duplicates().sort_values("Pclass"))


# ---------------------------------------------------------------------------
# 3. Normalization / Standardization
# ---------------------------------------------------------------------------
section("3. Normalization / Standardization")

# WHY it matters: Age (roughly 0-80) and Fare (roughly 0-65 after Part A's
# capping) sit on very different numeric scales. Many ML algorithms
# (distance-based ones like KNN/K-Means, and gradient-descent-based ones
# like logistic regression/neural nets) implicitly treat larger-magnitude
# columns as "more important" purely because of their scale, not because
# they're actually more predictive. Putting every numeric column on a
# comparable scale removes that distortion.
numeric_cols = ["Age", "Fare", "SibSp", "Parch"]

# Standardization (Z-score): (x - mean) / std -> mean 0, std 1.
# Best when a column is roughly normally distributed and you want to
# preserve how extreme a value is relative to the mean (e.g. for
# regression models, PCA).
standard_scaler = StandardScaler()
standardized = pd.DataFrame(
    standard_scaler.fit_transform(df[numeric_cols]),
    columns=[f"{c}_standardized" for c in numeric_cols],
)
print("Standardized (Z-score) - mean/std per column after transform:")
print(standardized.agg(["mean", "std"]).round(3))

# Normalization (Min-Max): (x - min) / (max - min) -> squashed into [0, 1].
# Best when you want a bounded range regardless of distribution shape
# (e.g. neural network inputs, or when the algorithm assumes non-negative
# inputs).
minmax_scaler = MinMaxScaler()
normalized = pd.DataFrame(
    minmax_scaler.fit_transform(df[numeric_cols]),
    columns=[f"{c}_normalized" for c in numeric_cols],
)
print("\nNormalized (Min-Max) - min/max per column after transform:")
print(normalized.agg(["min", "max"]).round(3))


# ---------------------------------------------------------------------------
# Assemble final feature-engineered dataset
# ---------------------------------------------------------------------------
section("Save feature-engineered dataset")

final_df = pd.concat(
    [
        df[["PassengerId", "Survived", "has_cabin"]],
        df[["Pclass_encoded"]],
        one_hot,
        standardized,
    ],
    axis=1,
)
final_df.to_csv("titanic_features.csv", index=False)
print(f"Saved titanic_features.csv: {final_df.shape[0]} rows x {final_df.shape[1]} columns")
print(final_df.head())
