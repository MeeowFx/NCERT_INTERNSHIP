# Task 11 - Comparative Analysis of Classification Models

PKCERT AI & Software Development Internship. 100 marks (Dataset
Preparation 15, Model Development 45, Model Evaluation & Comparison 30,
Recommendation & Conclusion 10).

## Contents

- `Task11_Classification_Model_Comparison.ipynb` - the notebook, already
  executed (every output/plot visible without re-running; a full re-run
  takes a few seconds).
- `titanic.csv` - dataset (reused from Tasks 04/05/08/09/10).
- `requirements.txt`

## Run it

```bash
pip install -r requirements.txt
jupyter notebook Task11_Classification_Model_Comparison.ipynb
```
or open the `.ipynb` directly in VS Code (Python + Jupyter extensions).

## What this is

A synthesis of Tasks 08 (Logistic Regression, Random Forest) and 09
(SVM) - the same three model families, trained side by side in one
notebook on the identical scaled train/test split, specifically to
compare them head to head.

## What's inside

- **Part A:** dataset prep + one shared `StandardScaler`-scaled feature
  set used for all three models (Random Forest doesn't need scaling, but
  using it anyway keeps every model's input identical for a clean
  comparison, and costs Random Forest nothing).
- **Part B:** Logistic Regression, Random Forest, and SVM (`rbf` kernel -
  the winner of Task 09's own kernel comparison on this dataset), all
  trained/tested on identical data.
- **Part C:** full metrics + confusion matrices for all three, a
  comparison table, and a strengths/weaknesses table grounded in
  Tasks 08-09's explanations.
- **Part D:** a genuine finding worth highlighting - **the four metrics
  don't agree on a single winner**. SVM wins accuracy (0.810) and
  precision (0.843); Logistic Regression wins F1 (0.724) and recall
  (0.667); Random Forest is third on every metric. The recommendation
  (Logistic Regression) is grounded in *why* F1 is the right primary
  metric here (no asymmetric error cost, same conclusion as Task 08),
  plus interpretability - and cross-checked against Task 08's independent
  conclusion on the same dataset, which agrees.

## A note on the results

Every number in Part D came from actually running the notebook and
reading the real comparison table back out - the four-way metric
disagreement (accuracy/precision favoring SVM, F1/recall favoring
Logistic Regression) is a real result from this run, used as a concrete
example of why picking a "best" model needs a stated reason for which
metric matters most, not just eyeballing one number.
