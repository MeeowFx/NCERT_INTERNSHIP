"""
Task 05 - Part B: Data Visualization (25 Marks)
==================================================

Uses the cleaned Titanic dataset from Part A. Produces 5 charts:
    1. Histogram          - Age distribution
    2. Boxplot             - Fare by passenger class
    3. Correlation heatmap - all numeric columns
    4. Count plot          - survival count by sex           (extra #1)
    5. Violin plot         - Age distribution by survival     (extra #2)

Run with:
    python3 part_b_visualization.py

Saves each chart as a PNG into charts/. Insight explanations for each
chart are in README.md - read the code + README side by side.
"""

import matplotlib
matplotlib.use("Agg")  # no display available in this environment - write straight to file
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import os 
os.chdir(os.path.dirname(os.path.abspath(__file__)))

sns.set_theme(style="whitegrid")  # Seaborn's global style - clean grid background

df = pd.read_csv("titanic_cleaned.csv")
CHARTS_DIR = "charts"


def save(fig, name: str) -> None:
    path = f"{CHARTS_DIR}/{name}"
    fig.savefig(path, dpi=120, bbox_inches="tight")
    plt.close(fig)
    print(f"[+] Saved {path}")


# ---------------------------------------------------------------------------
# 1. Histogram - Age distribution
# ---------------------------------------------------------------------------
# Beginner note: a histogram bins a continuous numeric column and counts how
# many rows fall in each bin - it shows the SHAPE of a distribution (where
# values cluster, whether it's skewed, etc.) in a way a plain .describe()
# table can't.
fig, ax = plt.subplots(figsize=(7, 5))
sns.histplot(df["Age"], bins=25, kde=True, ax=ax, color="#4C72B0")
ax.set_title("Age Distribution of Titanic Passengers")
ax.set_xlabel("Age")
ax.set_ylabel("Number of Passengers")
save(fig, "1_histogram_age.png")


# ---------------------------------------------------------------------------
# 2. Boxplot - Fare by class
# ---------------------------------------------------------------------------
# A boxplot summarizes a distribution's quartiles in one shape: the box is
# the IQR (25th-75th percentile, same IQR from Part A's outlier step), the
# line inside is the median, the whiskers extend to the non-outlier range,
# and individual dots beyond that are flagged outliers.
fig, ax = plt.subplots(figsize=(7, 5))
sns.boxplot(data=df, x="Pclass", y="Fare", hue="Pclass", palette="Set2", legend=False, ax=ax)
ax.set_title("Fare Distribution by Passenger Class")
ax.set_xlabel("Passenger Class")
ax.set_ylabel("Fare")
save(fig, "2_boxplot_fare_by_class.png")


# ---------------------------------------------------------------------------
# 3. Correlation heatmap
# ---------------------------------------------------------------------------
# A correlation heatmap shows, at a glance, how strongly every pair of
# numeric columns moves together (-1 = perfectly opposite, 0 = no linear
# relationship, +1 = perfectly together) - much faster to scan than a raw
# correlation table for more than a handful of columns.
numeric_df = df.select_dtypes(include="number").drop(columns=["PassengerId"])
corr = numeric_df.corr()

fig, ax = plt.subplots(figsize=(8, 6))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax)
ax.set_title("Correlation Heatmap (Numeric Columns)")
save(fig, "3_correlation_heatmap.png")


# ---------------------------------------------------------------------------
# 4. Count plot - Survival by sex (extra #1)
# ---------------------------------------------------------------------------
# A count plot is a bar chart of raw counts per category - here, split by
# both sex AND survival, to compare two categorical columns directly.
fig, ax = plt.subplots(figsize=(7, 5))
sns.countplot(data=df, x="Sex", hue="Survived", palette="Set1", ax=ax)
ax.set_title("Survival Count by Sex")
ax.set_xlabel("Sex")
ax.set_ylabel("Passenger Count")
ax.legend(title="Survived", labels=["No", "Yes"])
save(fig, "4_countplot_survival_by_sex.png")


# ---------------------------------------------------------------------------
# 5. Violin plot - Age by survival (extra #2)
# ---------------------------------------------------------------------------
# A violin plot is a boxplot + a smoothed distribution shape (like a
# histogram, turned sideways and mirrored) - it shows both the summary
# statistics AND the underlying distribution's shape in one chart.
fig, ax = plt.subplots(figsize=(7, 5))
sns.violinplot(data=df, x="Survived", y="Age", hue="Survived", palette="muted", legend=False, ax=ax)
ax.set_title("Age Distribution by Survival Outcome")
ax.set_xlabel("Survived (0 = No, 1 = Yes)")
ax.set_ylabel("Age")
save(fig, "5_violinplot_age_by_survival.png")

print("\nDone. 5 charts saved to charts/. See README.md for insights on each.")
