# Task 19 - Training Loops: Loss Functions, Optimizers, Epoch/Batch Management

PKCERT AI & Software Development Internship. 100 marks, Hard difficulty.
PyTorch 2.5.1, CPU-only. Seed 42 throughout unless stated otherwise.

## Contents
- `Task19_Training_Loops.ipynb` - executed notebook, zero errors.
- `penguins.csv` - dataset (same as Tasks 17/18, for continuity).
- `requirements.txt`

## Run
```bash
pip install -r requirements.txt
jupyter notebook Task19_Training_Loops.ipynb
```

## What's inside
- **Part A:** MSE/CrossEntropy/L1 from scratch, verified vs. PyTorch
  builtins (all within 1e-7); CE-vs-MSE gradient-saturation argument
  with a numeric demo; custom data+L2 loss with autograd verified against
  a hand derivation (7e-9 agreement); weighted cross-entropy for class
  imbalance with a before/after per-class gradient comparison.
- **Part B:** manual SGD, SGD+momentum, and Adam, each verified
  step-for-step against `torch.optim` on a toy quadratic (all agree to
  ~1e-7, float32 noise floor); a worked sparse-vs-dense-gradient example
  motivating Adam; a controlled SGD/SGD+momentum/Adam comparison on the
  real network; and a numeric L2-in-Adam vs. AdamW non-equivalence demo.
- **Part C:** batch/mini-batch/stochastic GD compared directly; `Dataset`
  + `DataLoader` with shuffling; a batch-size sweep (8/32/128/full) with
  wall-clock time and generalization gap; `StepLR` vs. fixed LR (**real
  result: the fixed LR won here** - included and explained rather than
  assumed away); gradient accumulation verified against direct large-
  batch gradients (1.5e-8 agreement); early stopping triggered on a
  deliberately-overfitting run, and gradient clipping triggered on a
  learning rate that provably explodes without it (loss -> inf
  unclipped, stable and convergent clipped).
- **Part D:** full experiment summary table, best trade-off discussion,
  two counter-intuitive findings grounded in the notebook's own numbers,
  and one concrete gotcha (an under-scaled gradient-accumulation loss)
  with how it was diagnosed and fixed.

## A note on the process

Several interpretation paragraphs were rewritten after execution because
the real numbers didn't match the first draft's assumption - most
notably Part C.4 (StepLR actually converged *worse* than a fixed LR on
this easy problem, not better) and Part C.6 (the first gradient-clipping
setup, lr=5.0, didn't actually explode - max grad norm only hit 1.48 -
so it was replaced with lr=20.0, verified beforehand to genuinely diverge
to `inf` loss without clipping). Every optimizer-trajectory and
gradient-check comparison in this notebook is a real diff against
`torch.optim`/autograd, not an asserted match.
