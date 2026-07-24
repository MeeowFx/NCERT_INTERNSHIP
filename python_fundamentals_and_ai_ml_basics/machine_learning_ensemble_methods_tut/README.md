# Task 14 - Ensemble Methods: Bagging & Boosting

PKCERT AI & Software Development Internship. 100 marks (Dataset
Preparation 15, Bagging 30, Boosting 40, Comparative Analysis &
Recommendation 15).

## Contents

- `Task14_Ensemble_Bagging_Boosting.ipynb` - the notebook, already
  executed (every output/plot visible without re-running; a full re-run
  takes a few seconds).
- `titanic.csv` - dataset (reused from Tasks 08-11).
- `requirements.txt`

## Run it

```bash
pip install -r requirements.txt
jupyter notebook Task14_Ensemble_Bagging_Boosting.ipynb
```
or open the `.ipynb` directly in VS Code (Python + Jupyter extensions).

## What's inside

- **Part A:** dataset prep, same as Tasks 08-11 (no scaling needed -
  every model here is tree-based).
- **Part B - Bagging:** a `BaggingClassifier` over 200 decision trees
  (deliberately not Random Forest again, to keep this a distinct
  implementation from earlier tasks), full metrics + confusion matrix,
  and an advantages/limitations/use-cases write-up.
- **Part C - Boosting:** XGBoost (the required deliverable) plus
  LightGBM as a bonus second implementation, both evaluated, and a real,
  timed comparison against Bagging - Bagging won on every accuracy-style
  metric in this run, while both Boosting models trained 6-7x faster.
- **Part D:** a recommendation grounded in the real numbers (Bagging, for
  this dataset specifically) with an explicit discussion of when that
  recommendation would flip - larger, noisier, higher-dimensional tabular
  data closer to Boosting's actual real-world applications (credit
  scoring, fraud detection).

## A note on the results

Every number in Part D was checked against the notebook's own executed
output before finalizing - including going back to update the exact
timing figures after a final re-run shifted them slightly from an earlier
draft (system-load noise on wall-clock timing, not a change in the
underlying result or its direction).
