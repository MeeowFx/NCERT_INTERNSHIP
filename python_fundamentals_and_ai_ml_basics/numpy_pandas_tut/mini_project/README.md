# Titanic Survival - Data Analysis Mini Project

Part C of Task 04 (NumPy & Pandas for Data Analysis). Run with:

```bash
python3 titanic_analysis.py
```

## 1. Dataset

- **Source:** [datasciencedojo/datasets](https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv) - the standard, widely-used Titanic training set (891 passengers).
- **Shape:** 891 rows x 12 columns.
- **Columns:** `PassengerId`, `Survived` (0/1 target), `Pclass` (1st/2nd/3rd class ticket), `Name`, `Sex`, `Age`, `SibSp` (siblings/spouses aboard), `Parch` (parents/children aboard), `Ticket`, `Fare`, `Cabin`, `Embarked` (port: C/Q/S).

## 2. Data Cleaning Process

| Column | Missing | Decision | Why |
|---|---|---|---|
| `Age` | 177 (19.9%) | Filled with the **median** (28.0) | Age is right-skewed by a small number of elderly, mostly first-class passengers - the median is more robust to that skew than the mean. Too much of the column (~20%) to just drop the rows. |
| `Embarked` | 2 (0.2%) | Filled with the **mode** (`"S"` - Southampton) | Only 2 rows affected; the overwhelming majority of passengers boarded at Southampton anyway, so this is a negligible, low-risk fix. |
| `Cabin` | 687 (77.1%) | **Dropped**, replaced with a boolean `has_cabin` flag | Too sparse (over 3/4 missing) to impute a specific cabin number meaningfully. But *whether* a cabin was recorded at all is not random - it strongly correlates with ticket class and fare (better-documented tickets tended to be pricier ones) - so converting it to presence/absence keeps the useful signal without inventing fake cabin numbers. |

After cleaning: **zero missing values** remain in every column used for analysis.

## 3. Analysis Performed

- Summary statistics (`.describe()`) across all numeric columns
- Survival rate by sex, by passenger class, and by class+sex combined
- Survival rate by age group (`pd.cut` into child / teen / young_adult / adult / senior)
- Survival rate by whether a cabin was recorded (`has_cabin`)
- Correlation between `Fare` and `Survived`

## 4. Key Findings

1. **Overall survival rate: 38.4%** (342 of 891 passengers).
2. **Sex was the single strongest predictor:** women survived at **74.2%** vs. men at **18.9%** - consistent with a "women and children first" evacuation policy.
3. **Class mattered a lot:** 1st class **63.0%** survival, 2nd class **47.3%**, 3rd class only **24.2%** - likely a mix of cabin location (proximity to lifeboats), and priority given during evacuation.
4. **Class and sex compound:** 1st-class women survived at **96.8%**, while 3rd-class men survived at only **13.5%** - the two effects stack rather than cancel out.
5. **Children had a survival edge:** the `child` age group (0-12) survived at **58.0%**, the highest of any age bracket, while `senior` (60+) was lowest at **22.7%**.
6. **Passengers with a recorded cabin survived far more often** (**66.7%** vs. **30.0%** for no cabin on record) - consistent with cabin presence being a proxy for wealthier, higher-class tickets rather than a direct causal effect of the cabin itself.
7. **Fare correlates positively with survival** (correlation = **0.257**) - a moderate, positive relationship, again largely explained through its link to passenger class.

**Overall conclusion:** survival on the Titanic was driven overwhelmingly by *who you were* (sex, age) and *what you could afford* (class, fare, cabin) rather than random chance - the data backs up the historical "women and children first, and money helped" account of the disaster.
