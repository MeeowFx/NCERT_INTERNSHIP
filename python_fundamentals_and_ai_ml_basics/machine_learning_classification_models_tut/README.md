# Task 08 - Classification Models

PKCERT AI & Software Development Internship. 100 marks (Logistic
Regression 30, Classification Metrics 30, Decision Tree & Random Forest
30, Comparative Analysis 10).

## Contents

- `Task08_Classification_Models.ipynb` - the notebook, already executed
  (every output/plot is visible without re-running).
- `titanic.csv` - dataset (reused from Tasks 04/05/07).
- `requirements.txt`

## Run it

```bash
pip install -r requirements.txt
jupyter notebook Task08_Classification_Models.ipynb
```
or open the `.ipynb` directly in VS Code (Python + Jupyter extensions).

## Dataset

Titanic, back to its original, classic use here: predicting the **binary**
`Survived` target (0/1). Tasks 04-05 explored this dataset and Task 07
used it for *regression* (`Fare`); this is the first task using it for
what it's actually famous for in ML teaching.

## What's inside

- **Part A - Logistic Regression:** dataset selection/prep (shared by
  every model in the notebook), a trained `LogisticRegression`, and an
  explanation of the sigmoid function / log-odds coefficients / a
  real-world application (medical screening).
- **Part B - Classification Metrics:** Accuracy/Precision/Recall/F1,
  a confusion matrix (plotted + interpreted), and a written explanation
  of why each metric matters and when to prioritize which.
- **Part C - Decision Trees & Random Forests:** a depth-limited
  `DecisionTreeClassifier` (plotted, so its actual split logic is
  visible), a `RandomForestClassifier` with a feature-importance chart,
  and a comparison table of their tradeoffs (interpretability,
  overfitting risk, variance, speed).
- **Part D - Comparative Analysis:** all three models side by side across
  all four metrics, plus a recommendation grounded in this run's actual
  numbers (Logistic Regression won on every metric here - see the
  notebook for the full reasoning, including one genuine metric
  disagreement: the Decision Tree had the *highest precision* of the
  three despite the *lowest* accuracy and recall).

## A note on the results

I ran the whole notebook end-to-end and pulled the real numbers back out
before writing the interpretation text, rather than describing generic
"expected" behavior - so Part D's recommendation reflects what this exact
setup actually produced (Logistic Regression: Accuracy 0.804, F1 0.724),
not a guess. Re-running with a different `random_state` may shift the
exact numbers slightly, though the overall pattern should hold.
