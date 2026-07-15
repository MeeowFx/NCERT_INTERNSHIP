# Task 09 - Support Vector Machines (SVM) & k-Nearest Neighbors (kNN)

PKCERT AI & Software Development Internship. 100 marks (Dataset
Preparation 15, SVM 35, kNN 35, Comparative Analysis 15).

## Contents

- `Task09_SVM_kNN.ipynb` - the notebook, already executed (every output/
  plot is visible without re-running; a full re-run takes under a minute).
- `titanic.csv` - dataset (reused from Tasks 04/05/08).
- `requirements.txt`

## Run it

```bash
pip install -r requirements.txt
jupyter notebook Task09_SVM_kNN.ipynb
```
or open the `.ipynb` directly in VS Code (Python + Jupyter extensions).

## Dataset

Titanic, same `Survived` binary target as Task 08 - deliberately reused
with the *same* feature set and split logic, so this task's SVM/kNN
results are directly comparable to Task 08's Logistic Regression/Decision
Tree/Random Forest results on the same data.

## What's inside

- **Part A - Dataset Prep:** description, missing-value/encoding handling
  (same as before), and **scaling** - explained as the key new step this
  task needs that Task 08 didn't, since SVM and kNN are both
  distance/margin-based rather than threshold- or coefficient-based.
  Scaler is fit on train only, then applied to test, to avoid leakage.
- **Part B - SVM:** all three common kernels (`linear`/`rbf`/`poly`)
  tried and compared, the best one (`rbf`, F1 0.717) taken forward,
  full metrics + confusion matrix, a 2-feature decision-boundary plot,
  and an explanation of the margin/support-vector/kernel-trick mechanics
  plus real applications (text classification, image classification,
  bioinformatics).
- **Part C - kNN:** a K=1-30 sweep plotted to justify the chosen K (14,
  accuracy 0.827) rather than guessing, full metrics + confusion matrix,
  the same 2-feature decision-boundary plot for a direct visual
  comparison against SVM's, and an explanation of the lazy-learning
  mechanics plus applications (recommendation systems, anomaly
  detection).
- **Part D - Comparative Analysis:** kNN beat SVM on **every** metric in
  this run (Accuracy 0.827 vs 0.810, F1 0.744 vs 0.717) - the notebook's
  recommendation is grounded in these actual numbers, with an honest
  discussion of when that recommendation would flip (e.g. much larger
  data, tighter production latency requirements).

## A note on the results

Every interpretation paragraph in this notebook was written *after*
actually running the code and reading the real printed numbers back out -
not from a generic "expected" template. That's also why Part D's
recommendation ended up favoring kNN specifically: my first pass had a
generic tie-breaker rule defaulting to SVM, but the actual results showed
kNN winning outright, so the write-up was corrected to match reality
before finalizing.
