# Task 06 - Exploratory Data Analysis Using Jupyter Notebook

PKCERT AI & Software Development Internship. 100 marks (Dataset Selection
10, EDA 50, Written Analysis 25, Notebook Organization 15).

## Contents

- `Task06_EDA_Gapminder.ipynb` - the notebook (already executed - open it
  and you'll see every output/chart without needing to re-run anything,
  though re-running top to bottom works too).
- `gapminder.csv` - the dataset the notebook reads.
- `requirements.txt`

## Dataset

Gapminder five-year interval extract (1,704 rows: 142 countries x 12 time
points, 1952-2007) - `country`, `year`, `pop`, `continent`, `lifeExp`,
`gdpPercap`. Source:
https://raw.githubusercontent.com/plotly/datasets/master/gapminderDataFiveYear.csv
Full description is in the notebook's Part A cell.

## Run it

```bash
pip install -r requirements.txt
jupyter notebook Task06_EDA_Gapminder.ipynb
```
(or open the `.ipynb` directly in VS Code - see below.)

## What's inside

- **Part A:** dataset source, size, features, and target-variable
  discussion.
- **Part B:** structure/dtypes/summary stats, then missing values +
  duplicates + inconsistent category labels - all three **intentionally
  injected** (the raw Gapminder extract is naturally clean) so this
  section has real problems to detect and fix rather than trivially
  reporting "none found," followed by six visualizations (one over the
  required five), each with its own interpretation directly underneath.
- **Part C:** written findings, patterns/insights, and an honest
  limitations section (correlation vs. causation, coarse time
  resolution, no sub-national detail, stops at 2007).
- **Part D:** the notebook's own structure - markdown headings and
  interpretation cells throughout, not just at the end.

## Using Jupyter Notebooks in VS Code

You don't need a separate Jupyter install/IDE - VS Code has native
`.ipynb` support. Setup:

1. Install the **Python** extension (`ms-python.python`) from the VS Code
   Extensions panel.
2. Install the **Jupyter** extension (`ms-toolsai.jupyter`) - VS Code
   usually prompts you to install this automatically the first time you
   open a `.ipynb` file, if you don't have it yet.
3. Make sure `jupyter`/`ipykernel` are installed in whichever Python
   environment you want to run cells in: `pip install jupyter ipykernel`
   (already in `requirements.txt` above).
4. Open `Task06_EDA_Gapminder.ipynb` directly in VS Code - it opens in
   VS Code's built-in notebook editor (cells, markdown rendering, inline
   plots, all native).
5. Click **Select Kernel** in the top-right of the notebook and choose
   your Python interpreter/venv (the one with `ipykernel` installed).
6. Run cells with the play button or `Shift+Enter`, same as classic
   Jupyter.

This is the same underlying Jupyter kernel/protocol as running
`jupyter notebook`/`jupyter lab` in a browser - VS Code is just a
different (and for most people, more convenient) front-end to it. You
only need the separate browser-based Jupyter if you specifically want
that interface, or need JupyterLab-specific features.
