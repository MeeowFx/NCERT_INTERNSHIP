# Task 15 - Model Persistence & Mini-Project

PKCERT AI & Software Development Internship. 100 marks (Saving Trained
Models 20, Loading & Verifying Models 20, End-to-End ML Pipeline 45,
Model Saving & Documentation 15).

## Contents

- `Task15_Model_Persistence_Mini_Project.ipynb` - the notebook, already
  executed (every output/plot visible without re-running; a full re-run
  takes a few seconds).
- `horse-colic.csv`, `horse-colic.names` - dataset + its data dictionary.
- `requirements.txt`

## Run it

```bash
pip install -r requirements.txt
jupyter notebook Task15_Model_Persistence_Mini_Project.ipynb
```
or open the `.ipynb` directly in VS Code (Python + Jupyter extensions).

## Dataset

**Horse Colic** - a new dataset for this task, distinct from every one
used in Tasks 04-14 (Titanic, Gapminder, Oil Spill). 300 real veterinary
records; target binarized to `survived` (1 = lived, 0 = died or was
euthanized). Chosen specifically because it has **genuine** missing data
(up to 82% in one column - not synthetically injected) and a real mix of
numeric/categorical/ordinal features, making preprocessing a real
judgment call rather than a checklist.

## What's inside

- **Part A - Saving:** a quick, minimally-processed `RandomForestClassifier`
  (numeric columns only, rows with missing values dropped) trained purely
  to demonstrate save/load mechanics, saved via both `pickle` and
  `joblib`.
- **Part B - Loading & Verifying:** both reloaded, predictions **and**
  predicted probabilities checked for an exact match against the
  original model (both `True`), plus a full pickle-vs-joblib comparison
  table covering when to use each.
- **Part C - Full Pipeline:** real EDA (missing-data chart, vital-sign
  boxplots by outcome, a non-ordinality check on `pain`), preprocessing
  via a `ColumnTransformer` (median/mode imputation, one-hot encoding,
  scaling) bundled into one `Pipeline` with a `RandomForestClassifier`,
  and evaluation - **including a real single-split-vs-CV discrepancy**
  (test accuracy 0.633 vs. 5-fold CV mean 0.752) that directly
  demonstrates Task 10's "don't trust one split" lesson on new data,
  rather than just citing it.
- **Part D:** the complete fitted `Pipeline` (preprocessing + model
  together, not just the raw classifier) saved via `joblib`, reloaded
  and re-verified, plus a full summary of findings and challenges.

## A note on the results

Every number in this notebook - the pickle/joblib exact-match checks,
the test-set metrics, and the CV scores - was verified against the
notebook's own executed output before finalizing. The single-split vs.
CV gap in Part C.5 is a real result from this exact run, not a
constructed example.
