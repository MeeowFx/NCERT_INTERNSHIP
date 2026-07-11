# Task 07 - Machine Learning Foundations

PKCERT AI & Software Development Internship. 100 marks + 10 bonus
(Train/Test Split Theory 20, Overfitting/Underfitting/Bias-Variance 20,
Linear Regression Theory & Implementation 30, Practical Coding 30,
Bonus: Polynomial Regression +10).

## Contents

- `Task07_ML_Foundations.ipynb` - the notebook, already executed (every
  output/plot is visible without re-running, though re-running top to
  bottom works too - takes well under a minute).
- `titanic.csv` - dataset for Parts C and D (reused from Tasks 04/05).
- `requirements.txt`

## Run it

```bash
pip install -r requirements.txt
jupyter notebook Task07_ML_Foundations.ipynb
```
or open the `.ipynb` directly in VS Code (Python + Jupyter extensions).

## What's inside

- **Part A:** why split data, typical ratios, a real `train_test_split`
  call, why `random_state` matters, validation vs. test set.
- **Part B:** overfitting/underfitting definitions, the bias-variance
  tradeoff, 5 practical mitigation techniques, and a **tuned synthetic
  dataset** (small on purpose - 45 points) that visibly shows the classic
  U-shape: high error at low polynomial degree (underfitting), a sweet
  spot around degree 3, then a widening train/test gap out to degree 14
  (overfitting) - a real dataset can't cleanly demonstrate this because
  you'd need to already know the true underlying function.
- **Part C:** the math (`y = mx + b` and its multi-feature extension),
  cost function + normal equation vs. gradient descent, then a real
  `LinearRegression` predicting Titanic `Fare` from `Pclass`/`Age`/
  `SibSp`/`Parch`/`Sex`, evaluated with MSE/RMSE/R² and a predicted-vs-
  actual plot.
- **Part D:** raw-CSV loading, missing-value + categorical handling, a
  reusable `split_data()` function, a 3-ratio comparison table (60/40,
  80/20, 90/10), 5-fold `cross_val_score`, a learning curve, and a full
  refactor into `load_data()` / `preprocess_data()` / `train_model()` /
  `evaluate_model()`.
