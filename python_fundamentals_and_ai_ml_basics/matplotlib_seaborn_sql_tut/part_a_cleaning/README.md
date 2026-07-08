# Part A - Data Cleaning & Preprocessing Report

Dataset: Titanic passenger manifest (891 passengers, 12 columns), same
source as Task 04:
https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv

Run: `python3 part_a_data_cleaning.py` (reads `titanic_raw.csv`, writes
`titanic_cleaned.csv`).

## Step 1 - Missing Values

| Column | Missing | Action | Reasoning |
|---|---|---|---|
| `Age` | 177 (19.9%) | Filled with **median** (28.0) | Right-skewed by a small number of elderly passengers - median is robust to that skew where mean wouldn't be. |
| `Embarked` | 2 (0.2%) | Filled with **mode** (`"S"`) | Only 2 rows affected; negligible impact either way. |
| `Cabin` | 687 (77.1%) | **Dropped**, replaced with boolean `has_cabin` | Too sparse to impute a specific value, but presence/absence itself carries signal (correlates with class/fare). |

## Step 2 - Duplicate Records

The real Titanic dataset has no true duplicate passengers (each row is a
unique person), so **5 synthetic exact-duplicate rows were injected on
purpose**, purely to give this step something real to detect - this is
called out explicitly in the script rather than silently reporting "0
duplicates found."

- Detected with `df.duplicated()` (flags rows that exactly match an
  earlier row across every column).
- Removed with `df.drop_duplicates(keep="first")` - keeps the first
  occurrence, drops the rest.
- Result: 896 rows -> back to the correct 891.

## Step 3 - Outliers

**Method:** IQR (interquartile range) rule - flag any value more than
1.5x the IQR beyond the 25th/75th percentile. Chosen over a simple
mean+3*std rule because it doesn't assume the data is normally
distributed (Fare in particular is heavily right-skewed).

| Column | IQR bounds | Outliers found | Decision |
|---|---|---|---|
| `Age` | [2.50, 54.50] | 66 rows (7.4%) | **Capped** (winsorized) to the bounds, not dropped - these are real elderly/very young passengers, not data errors. |
| `Fare` | [-26.72, 65.63] | 116 rows (13.0%) | **Capped** to the bounds - a handful of very expensive 1st-class tickets (up to 512.33) are genuine, not typos, but left uncapped they'd dominate any later scaling/model step. |

**Why cap instead of drop:** dropping ~180 rows (roughly 20% of the
dataset combined) to remove outliers would throw away real passengers and
bias the remaining data toward "average" cases. Capping keeps every
passenger while preventing a few extreme values from disproportionately
influencing later steps (visualizations, scaling, models).

## Result

`titanic_cleaned.csv` - 891 rows, 0 missing values, 0 duplicates, no
values outside the IQR bounds for `Age`/`Fare`. Used as the input for
Parts B (visualization), C (feature engineering), and D (SQL).
