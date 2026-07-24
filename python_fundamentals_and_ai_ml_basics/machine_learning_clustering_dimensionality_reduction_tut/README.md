# Task 12 - Clustering & Dimensionality Reduction

PKCERT AI & Software Development Internship. 100 marks (Dataset
Preparation 15, Clustering Techniques 45, Dimensionality Reduction 30,
Analysis & Conclusion 10).

## Contents

- `Task12_Clustering_Dimensionality_Reduction.ipynb` - the notebook,
  already executed (every output/plot visible without re-running; a full
  re-run takes well under a minute).
- `gapminder.csv` - dataset (reused from Task 06).
- `requirements.txt`

## Run it

```bash
pip install -r requirements.txt
jupyter notebook Task12_Clustering_Dimensionality_Reduction.ipynb
```
or open the `.ipynb` directly in VS Code (Python + Jupyter extensions).

## Dataset

Gapminder, reused from Task 06 but as a **2007-only snapshot** (142
countries, one row each) rather than the full multi-year panel -
clustering needs one row per entity, not repeated observations mixed
together. Features: `lifeExp`, `gdpPercap`, `pop`. `continent` is kept
aside, unused for clustering, purely to sanity-check the unsupervised
results afterward - this notebook never uses a target/label to guide
anything, consistent with genuinely unsupervised learning.

## What's inside

- **Part A:** dataset description, and log-transforming `gdpPercap`/`pop`
  *before* scaling (not just scaling alone) - since both are heavily
  right-skewed, plain `StandardScaler` wouldn't fix that skew on its own.
- **Part B - Clustering:** K-Means with `k` chosen via both the elbow
  method and silhouette score (data-driven max at k=2, silhouette 0.433),
  Hierarchical Clustering with a (truncated, for readability) dendrogram,
  and a direct comparison - K-Means and Hierarchical agree strongly with
  each other (ARI 0.89) and only modestly with `continent` (ARI ~0.26),
  interpreted as clustering finding a real "development level" axis that
  geography correlates with but doesn't determine.
- **Part C - Dimensionality Reduction:** PCA (93.9% variance retained in
  2D, with loadings showing PC1 is essentially the same development axis
  the clustering found, and PC2 is almost purely population) and t-SNE,
  both plotted colored by cluster and by continent for direct comparison,
  plus a full advantages/limitations/use-case table.
- **Part D:** ties all four methods (K-Means, Hierarchical, PCA, t-SNE)
  together - they independently converged on the same conclusion, which
  is used as the actual basis for trusting it, rather than any single
  method's result alone.

## A note on the results

Every number in this notebook's markdown interpretation cells was
verified against the notebook's own executed output before finalizing
(not written from a separate, similar-but-not-identical test run) - the
PCA loadings, ARI values, silhouette scores, and cluster means quoted in
the prose all match cell-for-cell what running this notebook actually
prints.
