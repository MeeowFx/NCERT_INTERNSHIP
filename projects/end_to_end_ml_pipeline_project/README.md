# Task 16 - End-to-End Machine Learning Pipeline Project

PKCERT AI & Software Development Internship - Capstone Project.
100 marks (Dataset Selection & Preparation 25, Model Development 35,
Model Evaluation 20, Project Documentation 20).

## Contents

- `Task16_End_to_End_ML_Pipeline.ipynb` - the notebook, already executed
  (every output/plot visible without re-running; a full re-run takes
  well under a minute).
- `telco_churn.csv` - dataset.
- `telco_churn_pipeline.joblib` - the final trained pipeline (generated
  by running the notebook; produced fresh if you re-run it).
- `requirements.txt`

## Run it

```bash
pip install -r requirements.txt
jupyter notebook Task16_End_to_End_ML_Pipeline.ipynb
```
or open the `.ipynb` directly in VS Code (Python + Jupyter extensions).

---

## 1. Dataset

**IBM Telco Customer Churn** - 7,043 customers of a fictional telecom
company, sourced from
[IBM's public sample dataset repository](https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv).
A new dataset for this task, distinct from every one used earlier in the
internship (Titanic, Gapminder, Oil Spill, Horse Colic) - chosen
specifically as a capstone dataset because it's a genuine business
problem with real data-quality issues, real feature-engineering
opportunities, and a real asymmetric cost between error types, rather
than a dataset that's clean or simple by design.

**Target:** `Churn` (Yes/No) - whether the customer canceled their
service. 26.5% churn rate - a real, moderate class imbalance.

**Features:** 21 raw columns spanning demographics (gender, senior
citizen status, partner/dependents), account details (tenure, contract
type, billing, charges), and subscribed services (phone, internet, and
6 add-ons). Full column-by-column breakdown is in the notebook's Part A.

## 2. Methodology

### 2.1 Data Cleaning
`TotalCharges` was stored as text and superficially showed zero missing
values - but 11 rows contained a blank string rather than a number, all
corresponding to `tenure == 0` (brand-new, not-yet-billed customers).
Fixed with a domain-informed rule (`TotalCharges = 0` for these rows)
rather than a generic median/mode imputation, since the "missingness"
here has a logical cause, not a random one.

### 2.2 Exploratory Data Analysis
Three findings directly shaped the modeling that followed:
- Churned customers skew heavily toward **low tenure**.
- **Month-to-month contracts** churn at a far higher rate than one/two-
  year contracts.
- **Higher monthly charges** associate with higher churn.

### 2.3 Feature Engineering
- **`num_services`** - count of the 6 add-on services a customer has
  subscribed to (validated post-hoc: churn rate drops steadily as this
  count rises, confirming a real, monotonic relationship).
- **`tenure_group`** - `tenure` bucketed into 5 ranges, directly
  motivated by the EDA finding that churn concentrates at low tenure.
- **Redundant-category cleanup** - collapsed `"No internet service"` /
  `"No phone service"` labels (present in several service columns) down
  to plain `"No"`, since that information is already captured separately
  by `InternetService`/`PhoneService`.

### 2.4 Preprocessing & Modeling Pipeline
A single `sklearn.Pipeline`: `ColumnTransformer` (StandardScaler on
numeric columns, OneHotEncoder on categorical columns) feeding into a
classifier - the entire preprocessing + model is one fitted, saveable
object (Task 15's lesson applied from the start).

Three models were trained and compared with 5-fold cross-validated
ROC-AUC, all using class-balancing (`class_weight="balanced"` /
`scale_pos_weight`) since a missed churner is a more costly error than a
false alarm:

| Model | CV ROC-AUC |
|---|---|
| Logistic Regression | 0.846 |
| **Random Forest** | **0.847** (selected) |
| XGBoost | 0.813 |

Random Forest was selected - narrowly ahead of Logistic Regression, and
clearly ahead of XGBoost despite XGBoost's strong reputation on tabular
business data in general (a reminder that model choice needs checking on
the actual data, not assumed from reputation alone).

## 3. Results

**Final Random Forest, evaluated on the held-out test set:**

| Metric | Score |
|---|---|
| Accuracy | 0.766 |
| Precision | 0.541 |
| Recall | 0.775 |
| F1-Score | 0.637 |
| ROC-AUC | 0.844 |

**Confusion matrix:** of 374 actual churners in the test set, 290 were
correctly identified (77.5% recall) and 84 were missed; 246 non-churners
were incorrectly flagged as at-risk. This precision/recall balance is a
deliberate result of the `class_weight="balanced"` choice, not an
accident - the model was tuned to prioritize catching churners over
minimizing false alarms, matching the stated business cost asymmetry.

**Top predictive features:** `Contract_Month-to-month`, `tenure`,
`MonthlyCharges`, `Contract_Two year`, and `TotalCharges` - directly
consistent with the EDA findings in Section 2.2, which is a good sign the
model learned genuine signal rather than a spurious pattern.

## 4. Conclusion

**Strengths:** the final model achieves a genuinely useful ROC-AUC
(0.844), its top features match what EDA independently found (making it
easier to trust and explain), and its recall/precision trade-off was a
deliberate, justified design choice rather than an unexamined default.

**Limitations:**
- **Modest precision (0.541)** - roughly half of flagged "at-risk"
  customers wouldn't actually have churned, a real cost for any
  retention campaign built on this model's output.
- **Correlation, not causation** - contract type strongly predicts
  churn, but this dataset can't establish whether changing a customer's
  contract type would *change* their churn likelihood, or whether it's
  merely a marker of customers who were already inclined to stay or
  leave.
- **A static snapshot** - every feature reflects a customer's current
  state, not behavioral trends over time, which a production system
  would likely benefit from adding.

**Overall:** this project applied nearly every concept from the
internship - EDA (Task 06), preprocessing and feature engineering (Task
05), a proper train/test methodology with cross-validation (Tasks 07,
10), multiple classification models including an ensemble comparison
(Tasks 08, 14), class-imbalance handling (Task 13), a full sklearn
`Pipeline` with model persistence (Task 15) - as one coherent, real
project rather than as isolated exercises, which was the actual point of
this capstone.
