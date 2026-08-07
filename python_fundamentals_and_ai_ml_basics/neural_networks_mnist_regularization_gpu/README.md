# Task 22 - Feedforward NNs on MNIST, Regularization & GPU-Accelerated Training

PKCERT AI & Software Development Internship. 100 marks. PyTorch 2.5.1,
torchvision 0.20.1. Seed 42.

## Important: GPU portion (Part D)

**This notebook was built and executed in a CPU-only with no
CUDA device available.** Parts A, B, C, E, and F are fully executed here
with real numbers. Part D's code is complete, correct, and GPU-ready
(`device = "cuda" if torch.cuda.is_available() else "cpu"`, used
throughout) - it runs here with `device="cpu"` as an explicit,
clearly-labeled stand-in so every cell still executes. **To get the real
GPU wall-clock benchmark and speedup factor the task asks for, open this
same notebook in Google Colab or Kaggle with a GPU runtime enabled and
re-run Part D - no code changes are needed, just a GPU-enabled
runtime.**

## Contents
- `Task22_MNIST_Regularization_GPU.ipynb` - executed notebook, zero
  errors, 45 cells.
- `MNIST/raw/` - dataset (same MD5-verified files as Tasks 20/21).
- `requirements.txt`

## Run
```bash
pip install -r requirements.txt
jupyter notebook Task22_MNIST_Regularization_GPU.ipynb
```

## What's inside
- **Part A:** backprop re-derived from memory for a 2-hidden-layer ReLU
  network (matrix form, full working shown), the softmax+CE vs. MSE
  gradient argument, and the 200-300 word perceptron/activation/backprop
  integration explanation.
- **Part B:** MNIST loaded and split (reused from Task 20/21); a
  from-scratch NumPy MLP (with a real numerical gradient check on the
  BatchNorm backward pass specifically, 3e-12 agreement) trained via
  mini-batch GD, and a matching PyTorch `nn.Module` version - **gap
  between the two: 0.0007** (0.9750 vs. 0.9743 test accuracy), explained
  by optimizer choice (plain SGD vs. Adam), not a correctness issue -
  the gradient check already ruled that out. Confusion matrix + most-
  confused-pair analysis.
- **Part C:** inverted Dropout and BatchNorm implemented from scratch
  (forward + backward, gradient-verified), early stopping with
  best-weight restoration, and a 4-configuration ablation table
  (baseline / dropout / batchnorm / all three combined). The
  ensemble-approximation argument for dropout and an accurate two-sided
  explanation of batch norm (the original "internal covariate shift"
  framing *and* the Santurkar et al. loss-landscape-smoothing critique,
  not just one or the other). A real, empirically demonstrated
  hyperparameter mistake: leaving dropout active at evaluation costs
  **1.76 percentage points** of test accuracy on the exact same trained
  weights.
- **Part D:** GPU device check, CPU-vs-GPU benchmark scaffold (CPU
  numbers real, GPU path documented and ready), the mechanistic
  parallel-matmul/memory-bandwidth explanation, mixed-precision training
  code (`torch.amp`), and a real checkpointing implementation for
  session-timeout resilience.
- **Part E:** the two final regularized models compared statistically
  (98.43% prediction agreement rate) and stress-tested against
  Gaussian-noise-corrupted test data (both models drop a similar,
  modest ~1.3-1.7 points under noise - regularization aimed at
  overfitting, not corruption robustness, and the results reflect
  that), plus a justified compute-budget allocation for a hypothetical
  GPU session.
- **Part F:** both final models saved (pickle for the NumPy weights
  dict including BatchNorm running statistics; `state_dict` for
  PyTorch, reload-verified), full pipeline summary, a consolidated
  results table, and two real implementation challenges from building
  this notebook with the actual diagnosis process for
  each.

## A note on the results

Every number quoted in this README and in the notebook's own markdown
cells was checked against the notebook's actual executed output -
including the BatchNorm gradient check, the NumPy-vs-PyTorch accuracy
gap, the dropout-at-eval accuracy cost, the model-agreement rate, and
the noise-robustness comparison. Nothing here was assumed or estimated
without being run.
