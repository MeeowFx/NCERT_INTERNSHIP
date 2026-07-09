# Task 05 - Data Preprocessing, Visualization & SQL Fundamentals

PKCERT AI & Software Development Internship. Total: 100 marks (Cleaning 30,
Visualization 25, Feature Engineering 20, SQL 25).

Same dataset throughout (Titanic, reused from Task 04) so each part builds
on the previous one's output instead of starting fresh each time - same
revision-to-advanced approach as Task 04: every script explains a concept
from "what/why" up to a more advanced variant, in comments and printed
output, not just working silently.

```
task05_preprocessing_viz_sql/
├── part_a_cleaning/
│   ├── titanic_raw.csv
│   ├── part_a_data_cleaning.py     -> titanic_cleaned.csv
│   └── README.md                   preprocessing report
├── part_b_visualization/
│   ├── titanic_cleaned.csv
│   ├── part_b_visualization.py     -> charts/*.png
│   ├── charts/
│   └── README.md                   insight per chart
├── part_c_feature_engineering/
│   ├── titanic_cleaned.csv
│   ├── part_c_feature_engineering.py -> titanic_features.csv
├── part_d_sql/
│   ├── titanic_cleaned.csv
│   ├── db.py                       SQLAlchemy engine (SQLite/Postgres/Neon)
│   ├── models.py                   ORM models: Passenger, Port
│   ├── load_data.py                builds the database
│   ├── queries.py                  SELECT/WHERE/GROUP BY/JOIN
│   └── README.md                   how to switch to Neon / local Postgres
└── requirements.txt
```

Run in order (each part after A depends on `titanic_cleaned.csv`):

```bash
pip install -r requirements.txt or run with uv

cd part_a_cleaning && python3 part_a_data_cleaning.py && cd ..
cd part_b_visualization && python3 part_b_visualization.py && cd ..
cd part_c_feature_engineering && python3 part_c_feature_engineering.py && cd ..
cd part_d_sql && python3 load_data.py && python3 queries.py && cd ..
```

## Part A - Data Cleaning & Preprocessing (30 marks)

Missing values (median/mode/flag, same reasoning as Task 04), 5
synthetic duplicate rows injected then detected/removed with
`.duplicated()`/`.drop_duplicates()`, and IQR-based outlier detection on
`Age`/`Fare` with capping (not dropping) as the chosen strategy. Full
step-by-step report: [`part_a_cleaning/README.md`](part_a_cleaning/README.md).

## Part B - Data Visualization (25 marks)

Histogram (Age), boxplot (Fare by class), correlation heatmap, plus two
extra charts (count plot of survival by sex, violin plot of age by
survival) - all Matplotlib + Seaborn. Per-chart insights:
[`part_b_visualization/README.md`](part_b_visualization/README.md).

## Part C - Feature Engineering (20 marks)

Identifies which columns are genuinely categorical (vs. numeric-looking
but categorical, like `Pclass`), one-hot encodes nominal features
(`Sex`, `Embarked`), label-encodes the ordinal one (`Pclass`), and both
standardizes (Z-score) and normalizes (Min-Max) the numeric columns with
an explanation of when to reach for each. Produces `titanic_features.csv`.

## Part D - SQL Fundamentals with Python (25 marks)

Built with **SQLAlchemy** as the ORM. Two related tables (`passengers`,
`ports`) so the JOIN requirement has something real to join. Demonstrates
SELECT, WHERE, GROUP BY, and JOIN both as ORM expressions and as the
equivalent raw SQL side by side. Defaults to a local SQLite file with zero
setup; switches to **Neon cloud Postgres** or a **local Postgres server**
by changing one environment variable (`DATABASE_URL`) - no code changes.
Full setup instructions for both: [`part_d_sql/README.md`](part_d_sql/README.md).

**Sanity check that ties it all together:** Part D's GROUP BY query
against the real SQL database returns the exact same class survival rates
(63.0% / 47.3% / 24.2%) as Task 04's pandas analysis on the same cleaned
data - good confirmation that nothing got silently corrupted between
CSV -> pandas -> SQL.

## Next Steps (possible extensions)

- Add an `alembic` migration setup instead of `Base.metadata.create_all()`,
  for schema changes over time rather than a drop-and-recreate script.
- Add indexes (`Index("ix_passengers_pclass", Passenger.pclass)`) and
  compare query plans (`EXPLAIN`) before/after on a larger dataset.
- Wrap `part_c_feature_engineering.py`'s encoders in a `sklearn.Pipeline`
  so the exact same transform can be replayed on new/unseen data later.
