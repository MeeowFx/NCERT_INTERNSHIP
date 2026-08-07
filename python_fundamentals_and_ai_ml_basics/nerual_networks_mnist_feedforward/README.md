# Task 20 - Feedforward Neural Network on MNIST

PKCERT AI & Software Development Internship. 100 marks, Hard difficulty.
PyTorch 2.5.1, torchvision 0.20.1, CPU-only. Seed 42.

## Contents
- `Task20_MNIST_Feedforward.ipynb` - executed notebook, zero errors.
- `MNIST/raw/` - the 4 MNIST idx files (train/test images+labels),
  pre-downloaded so `torchvision.datasets.MNIST(download=False)` loads
  instantly with no network access needed.
- `requirements.txt`

## Run
```bash
pip install -r requirements.txt
jupyter notebook Task20_MNIST_Feedforward.ipynb
```

## What's inside
- **Part A:** genuine 90/10 train/validation split (test set kept as
  torchvision provides it), normalization stats computed from the
  **training split only** (with the leakage explanation, and a real
  leakage bug this exact pipeline had and was fixed - see D.4), shapes
  printed at every pipeline stage, a visualized sample batch, and a
  per-split class-balance table.
- **Part B:** 784->128->64->10 architecture with widths justified by
  tapering capacity down toward the 10-class output; ReLU-vs-saturating-
  activation gradient argument; logits+CrossEntropyLoss numerically
  confirmed identical to softmax+NLLLoss (diff = 0.0) with the
  log-sum-exp stability argument for why the fused form is still
  preferred; parameter count hand-calculated (109,386) and verified
  exactly against `sum(p.numel()...)`.
- **Part C:** full training run (Adam, lr=1e-3, batch 128, 8 epochs) with
  loss/accuracy curves and the actual best-validation-loss epoch
  identified; final test metrics (97.43% accuracy, 0.9741 macro F1);
  confusion matrix with the real most-confused pair identified
  numerically (**true 9 predicted as 4**, 16 times); a hidden-width
  ablation (128/64 vs. 32/16: 4.2x fewer parameters, real cost of 1.37
  points of test accuracy); state_dict saved/reloaded and predictions
  verified to match exactly on a held-out batch.
- **Part D:** results table, figure interpretations, the ablation
  finding with corrected numbers (see below), a real data-leakage bug
  this notebook's own pipeline had during development and how it was
  fixed, and full reproducibility documentation.

## A note on the results

Every number was checked against actual execution before finalizing -
including the D.3 ablation write-up, which initially assumed a much
smaller accuracy cost than the real result (1.37 percentage points, not
"a small fraction of a point") and was rewritten to match.
