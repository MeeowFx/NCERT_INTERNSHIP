"""
Task 04 - Part B: Pandas Fundamentals (30 Marks)
==================================================

Same structure as Part A: each section starts at "beginner" (what/why) and
builds to more advanced usage. Run with:

    python3 part_b_pandas_fundamentals.py
"""

import numpy as np
import pandas as pd


def section(title: str) -> None:
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)


# ---------------------------------------------------------------------------
# 1. Series and DataFrames
# ---------------------------------------------------------------------------
section("1. Creating and manipulating Series and DataFrames")

# Beginner: a Series is a single labeled column of data - think "one column
# of a spreadsheet, with row labels attached". The labels are called the
# "index".
prices = pd.Series([250000, 310000, 175000, 420000],
                    index=["house_a", "house_b", "house_c", "house_d"],
                    name="price")
print("A Series (labeled 1D data):\n", prices)
print("\nAccess by label  prices['house_b']:", prices["house_b"])
print("Access by position prices.iloc[0] :", prices.iloc[0])

# A DataFrame is a table made of several Series sharing the same index -
# i.e. multiple labeled columns.
df = pd.DataFrame({
    "price": [250000, 310000, 175000, 420000, 199000],
    "bedrooms": [3, 4, 2, 5, 3],
    "sqft": [1400, 1800, 950, 2600, 1300],
    "city": ["Lahore", "Karachi", "Lahore", "Islamabad", "Karachi"],
})
print("\nA DataFrame (a full table):\n", df)

# Manipulating it: adding a derived column is as simple as assigning to a
# new column name - this operation is itself vectorized (see Part A, #4).
df["price_per_sqft"] = df["price"] / df["sqft"]
print("\nAfter adding a derived column 'price_per_sqft':\n", df)

# Intermediate: quick structural/statistical overview of a whole DataFrame.
print("\ndf.info():")
df.info()
print("\ndf.describe() (summary statistics for numeric columns):\n", df.describe())


# ---------------------------------------------------------------------------
# 2. Indexing, filtering, sorting, selection
# ---------------------------------------------------------------------------
section("2. Indexing, filtering, sorting, selection")

# Beginner: select a single column (returns a Series) or several columns
# (returns a DataFrame).
print("Single column df['price']:\n", df["price"])
print("\nMultiple columns df[['city', 'price']]:\n", df[["city", "price"]])

# .loc uses LABELS, .iloc uses POSITIONS - a very common beginner mix-up.
print("\ndf.loc[0]   (row labeled 0):\n", df.loc[0])
print("\ndf.iloc[0]  (row at position 0 - same thing here since the index is 0..n):\n", df.iloc[0])

# Filtering: a boolean condition on a column, used to select matching rows -
# directly analogous to the NumPy boolean masking from Part A.
expensive = df[df["price"] > 200000]
print("\nRows where price > 200000:\n", expensive)

karachi_and_cheap = df[(df["city"] == "Karachi") & (df["price"] < 250000)]
print("\nRows where city == 'Karachi' AND price < 250000 (combine with &):\n", karachi_and_cheap)

# Sorting.
by_price = df.sort_values("price", ascending=False)
print("\nSorted by price, descending:\n", by_price)

# Advanced selection: .loc with a boolean mask AND a specific column list
# at the same time - filter rows and pick columns in a single expression.
advanced_selection = df.loc[df["bedrooms"] >= 3, ["city", "bedrooms", "price"]]
print("\ndf.loc[bedrooms >= 3, ['city','bedrooms','price']]:\n", advanced_selection)


# ---------------------------------------------------------------------------
# 3. groupby
# ---------------------------------------------------------------------------
section("3. groupby operations to summarize datasets")

# Beginner: groupby = "split the table into groups sharing a value, do a
# calculation within each group, then combine the results" (split-apply-
# combine). Here: average price per city.
avg_price_by_city = df.groupby("city")["price"].mean()
print("Average price per city:\n", avg_price_by_city)

# Intermediate: multiple aggregations at once with .agg().
summary_by_city = df.groupby("city").agg(
    avg_price=("price", "mean"),
    max_price=("price", "max"),
    total_bedrooms=("bedrooms", "sum"),
    listings=("price", "count"),
)
print("\nMultiple aggregations per city (.agg):\n", summary_by_city)

# Advanced: groupby + a custom function via .apply() - e.g. the row with
# the highest price_per_sqft in each city.
best_value_row_per_city = df.loc[df.groupby("city")["price_per_sqft"].idxmin()]
print("\nCheapest price-per-sqft listing in each city:\n", best_value_row_per_city)


# ---------------------------------------------------------------------------
# 4. Merging and joining DataFrames
# ---------------------------------------------------------------------------
section("4. Merge and join multiple DataFrames")

# Beginner: two related tables, like two tables in a real database -
# a "cities" lookup table and our existing listings table.
cities = pd.DataFrame({
    "city": ["Lahore", "Karachi", "Islamabad", "Peshawar"],
    "province": ["Punjab", "Sindh", "Federal", "KPK"],
})
print("Lookup table 'cities':\n", cities)

# INNER join (default): keep only rows whose 'city' exists in BOTH tables.
inner = df.merge(cities, on="city", how="inner")
print("\nINNER merge (df + cities, keep matches only):\n", inner[["city", "province", "price"]])

# LEFT join: keep every row from the left table (df), filling in NaN where
# there's no match in the right table (cities).
listings_incl_unmatched = pd.concat(
    [df, pd.DataFrame([{"price": 260000, "bedrooms": 3, "sqft": 1500, "city": "Multan", "price_per_sqft": 173.3}])],
    ignore_index=True,
)
left = listings_incl_unmatched.merge(cities, on="city", how="left")
print("\nLEFT merge (every listing kept; 'Multan' has no match -> province is NaN):\n",
      left[["city", "province", "price"]])

# Advanced: explain WHY the row counts differ.
print(
    f"\nRow counts -> inner: {len(inner)}, left: {len(left)}, "
    f"original listings: {len(listings_incl_unmatched)}."
)
print(
    "Explanation: inner drops the 'Multan' listing because 'Multan' isn't in "
    "the cities lookup table. left keeps it and fills the missing 'province' "
    "with NaN, since a left join always preserves every row from the table "
    "on the left, matched or not."
)

print("\nDone. All Part B requirements demonstrated: Series/DataFrame "
      "creation & manipulation, indexing/filtering/sorting/selection, "
      "groupby summaries, and merge/join with an explanation of results.")
