# Task 04 - NumPy & Pandas for Data Analysis

PKCERT AI & Software Development Internship. Total: 100 marks (NumPy 40,
Pandas 30, Mini Project 30).

## How this is structured

Each script is written as a **revision-to-advanced walkthrough**: it starts
from "what is this and why does it exist" as if you'd never touched
NumPy/Pandas before, then climbs to the more advanced usage within the same
run. Nothing here assumes you already know the library - but nothing here
stops at beginner level either.

```
task04_numpy_pandas_tut/
├── numpy_fundamentals.py    # Part A (40 marks)
├── pandas_fundamentals.py   # Part B (30 marks)
└── mini_project/                   # Part C (30 marks)
    ├── titanic.csv
    ├── titanic_analysis.py
    └── README.md                   # dataset write-up + findings
```

Run each file directly - every section prints its own output so you can
follow along line by line instead of just reading code:

```bash
python3 numpy_fundamentals.py
python3 pandas_fundamentals.py
cd mini_project && python3 titanic_analysis.py
```

## Part A - NumPy Fundamentals (40 marks)

1. **Array creation** - 1D/2D arrays from lists, `zeros`/`ones`/`arange`/
   `linspace`/`eye`, and seeded random arrays for reproducibility.
2. **Indexing, slicing, reshaping, math** - element/row/column access,
   sub-blocks, `.reshape()`/`.flatten()`, elementwise arithmetic, and boolean
   masking.
3. **Broadcasting** - combining arrays of different shapes without manual
   loops, with a worked (1,4)+(3,4) and (3,1)+(1,4) example, and *why* it's
   faster/cleaner than writing the loop yourself.
4. **Vectorized ops vs. loops** - a real timed comparison (Python list
   comprehension vs. `array ** 2`) squaring 2,000,000 numbers, printing the
   actual speedup on this machine.
5. **Linear algebra** - dot product, elementwise `*` vs. matrix `@`
   multiplication (a very common point of confusion), transpose, determinant,
   and inverse (with a sanity check that `M @ inverse(M) ~= identity`).

## Part B - Pandas Fundamentals (30 marks)

1. **Series & DataFrames** - what a Series/DataFrame actually is (labeled
   columns sharing an index), building one, adding a derived column,
   `.info()` / `.describe()`.
2. **Indexing, filtering, sorting, selection** - column vs. multi-column
   selection, `.loc` vs `.iloc` (label vs. position - another common
   mix-up), boolean filtering with `&`, `.sort_values()`, and combined
   row-filter + column-select in one `.loc[...]` call.
3. **groupby** - single-column `.mean()`, multi-aggregation `.agg()`, and an
   `.idxmin()`-based "cheapest per group" advanced example.
4. **Merge/join** - inner vs. left join on a small lookup table, with an
   explicit explanation of *why* the resulting row counts differ (a left
   join keeps unmatched rows and fills `NaN`; inner drops them).

## Part C - Mini Project: Titanic Survival Analysis (30 marks)

Full dataset description, cleaning decisions (with reasoning for each
column), analysis performed, and key findings are in
[`mini_project/README.md`](mini_project/README.md). Short version: **sex**
and **passenger class** were, by a wide margin, the two strongest predictors
of survival in this dataset.

## Concept -> Where it lives (quick index)

| Concept | File |
|---|---|
| Array creation (`zeros`, `arange`, `linspace`, `eye`, seeded random) | `numpy_fundamentals.py` S1 |
| Indexing / slicing / reshaping / elementwise math / boolean masking | `numpy_fundamentals.py` S2 |
| Broadcasting | `numpy_fundamentals.py` S3 |
| Vectorization vs. loops (timed) | `numpy_fundamentals.py` S4 |
| Dot product, matmul, transpose, determinant, inverse | `numpy_fundamentals.py` S5 |
| Series / DataFrame creation & derived columns | `pandas_fundamentals.py` S1 |
| `.loc` / `.iloc` / boolean filtering / sorting | `pandas_fundamentals.py` S2 |
| `groupby` + `.agg()` + `.idxmin()` | `pandas_fundamentals.py` S3 |
| `merge()` inner vs. left join | `pandas_fundamentals.py` S4 |
| Missing-value cleaning (median/mode/flag strategies) | `mini_project/titanic_analysis.py` S2 |
| Summary statistics & multi-factor groupby EDA | `mini_project/titanic_analysis.py` S3-4 |

## Next Steps (possible extensions)

- Add `matplotlib`/`seaborn` visualizations (bar charts of survival by
  class/sex, an age histogram) alongside the printed tables.
- Add a small `pytest` suite asserting the cleaned DataFrame has zero
  nulls and that known survival-rate figures don't silently drift.
- Parameterize `titanic_analysis.py` with `argparse` so it can run against
  any similarly-shaped CSV, not just this one Titanic file.
