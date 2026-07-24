# Task 13 - Advanced Model Evaluation & Handling Imbalanced Data

PKCERT AI & Software Development Internship. 100 marks (Dataset
Preparation 15, Advanced Model Evaluation 35, Handling Imbalanced Data
35, Comparative Analysis & Recommendation 15).

## Contents

- `Task13_Advanced_Model_Evaluation.ipynb` - the notebook, already
  executed (every output/plot visible without re-running; a full re-run
  takes a few seconds).
- `oil-spill.csv` - dataset.
- `requirements.txt`

## Run it

```bash
pip install -r requirements.txt
jupyter notebook Task13_Advanced_Model_Evaluation.ipynb
```
or open the `.ipynb` directly in VS Code (Python + Jupyter extensions).

## Dataset

**A new dataset for this task, deliberately.** Titanic (used in Tasks
08-11) is only mildly imbalanced (~62/38) - not enough to make SMOTE or
class weighting show a real effect. This task uses the **Oil Spill
dataset** (Kubat, Holte & Matwin, 1998; via
[jbrownlee/Datasets](https://github.com/jbrownlee/Datasets)) instead - 937
satellite radar image patches, 49 numeric computer-vision features, and a
**genuinely, severely imbalanced** real target: only 41 of 937 patches
(4.4%) show an actual oil spill.

## What's inside

- **Part A:** dataset description, dropping one zero-variance feature,
  and `stratify=y` on the split (essential, not optional, with only 41
  positive cases total).
- **Part B - Advanced Evaluation:** a baseline Logistic Regression, a
  real ROC curve + AUC (0.942 - the model ranks well even before any
  imbalance handling), and a learning curve (small train/CV gap -> good
  generalization, not overfitting).
- **Part C - Handling Imbalance:** class-imbalance analysis (an
  "always predict no-spill" model scores 95.7% accuracy - nearly
  matching the real baseline's 95.2%, the concrete illustration of why
  accuracy misleads here), SMOTE (fit on the training set only - with an
  explicit note on why fitting it on test data would invalidate the
  evaluation), and class weighting - full metrics + confusion matrices
  for all three.
- **Part D:** Class Weighting recommended, on real numbers - it has the
  best Recall (0.875, catching 7 of 8 real spills) **and** the best
  ROC-AUC (0.954) of all three approaches, plus it's simpler than SMOTE
  (no resampling step, no risk of accidentally balancing the test set).
  The recommendation is explicitly grounded in oil-spill detection's
  asymmetric error cost (a missed spill is far worse than a false alarm),
  not just "highest number wins."

## A note on the results

Every number in this notebook - including the ROC-AUC, the learning
curve's train/CV gap, and every value in Part D's comparison table - was
verified against the notebook's own executed output before finalizing.
The recall/accuracy trade-off pattern across baseline -> SMOTE -> class
weighting, and class weighting's win on both recall and ROC-AUC
specifically, are real results from this run.
