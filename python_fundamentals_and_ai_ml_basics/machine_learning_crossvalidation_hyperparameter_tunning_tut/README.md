# Task 10 - Cross-Validation & Hyperparameter Tuning

PKCERT AI & Software Development Internship. 100 marks (Dataset
Preparation 15, Cross-Validation 30, Hyperparameter Tuning 40,
Comparative Analysis 15).

## Contents

- `Task10_CV_Hyperparameter_Tuning.ipynb` - the notebook, already executed
  (every output/plot is visible without re-running). A full re-run takes
  roughly a minute (the Grid/Randomized search cells are the slow part,
  ~25-30s each, deliberately sized to stay fast - see the note below).
- `titanic.csv` - dataset (reused from Tasks 04/05/08/09).
- `requirements.txt`

## Run it

```bash
pip install -r requirements.txt
jupyter notebook Task10_CV_Hyperparameter_Tuning.ipynb
```
or open the `.ipynb` directly in VS Code (Python + Jupyter extensions).

## Dataset & model

Titanic, same `Survived` target and feature set as Tasks 08/09, for
direct comparability. Model: `RandomForestClassifier`, chosen because it
has several interacting hyperparameters - exactly the setting where
tuning *search* earns its keep over hand-guessing.

## What's inside

- **Part A:** dataset prep (no scaling needed - tree-based model, same
  reasoning as Task 08).
- **Part B - Cross-Validation:** a baseline model evaluated both on one
  train/test split (0.816 accuracy) and via 5-fold `StratifiedKFold`
  cross-validation (mean 0.824, std 0.020) - with an interpretation of
  why the CV mean is the more trustworthy number, and what the std tells
  you the mean alone can't.
- **Part C - Hyperparameter Tuning:** both `GridSearchCV` (24 combos, 120
  fits, 24.8s, best CV 0.837) and `RandomizedSearchCV` (20 sampled combos
  from a much larger continuous space, 100 fits, 31.4s, best CV 0.831)
  actually timed and run, with both tuned models evaluated on the test
  set (metrics + confusion matrices).
- **Part D - Comparative Analysis:** a genuinely interesting real result -
  **both tuned models scored higher on CV but lower on the actual test
  set than the untuned baseline** - used as a concrete, honest
  illustration of why Part B's "trust the CV score, not one split"
  point matters, rather than smoothing it over. Also covers
  Grid vs. Randomized tradeoffs (including the real result that
  Randomized was *slower*, not faster, here - because its wider parameter
  ranges happened to sample some more expensive forests) and a final
  recommendation with the reasoning for when each approach fits best.


