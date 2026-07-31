# Task 18 - Intro to PyTorch

PKCERT AI & Software Development Internship. 100 marks. Builds directly
on Task 17 - PyTorch's autograd/nn.Module are required here (opposite of
Task 17's from-scratch requirement).

## Contents
- `Task18_Intro_to_PyTorch.ipynb` - executed notebook (PyTorch 2.5.1,
  CPU-only).
- `penguins.csv` - same dataset as Task 17 Part C, for direct comparison.
- `requirements.txt`

## Run
```bash
pip install -r requirements.txt
jupyter notebook Task18_Intro_to_PyTorch.ipynb
```

## What's inside
- **Part A:** 5 ways to create tensors, indexing/slicing/`view` vs.
  `reshape`/broadcasting, a fair (warmed-up, averaged) NumPy-vs-PyTorch
  matmul timing comparison, and a memory-sharing demonstration between
  `torch.from_numpy`/`.numpy()`.
- **Part B:** computational graph explanation, `.backward()`/`.grad`
  verified against a hand-calculated derivative, gradient accumulation
  demonstrated concretely (and fixed with `zero_grad()`), `no_grad()`/
  `.detach()` with examples, and **autograd's gradient diffed directly
  against Task 17's manual derivation** - agreement to ~6e-08.
- **Part C:** same 4-8-3 architecture as Task 17, built as an
  `nn.Module`, trained with `CrossEntropyLoss` + `Adam`, full metrics +
  confusion matrix, a three-way comparison (Task 17 NumPy vs. this
  PyTorch model vs. scikit-learn) where PyTorch was actually the
  *slowest* of the three at this small scale - framework overhead that
  doesn't pay off yet at this size - and an optimizer/learning-rate
  hyperparameter sweep with a genuinely counter-intuitive finding (the
  lowest-loss runs weren't the highest-accuracy ones).
- **Part D:** `state_dict` saved/reloaded and verified, pipeline summary,
  2+ concrete differences from Task 17's manual implementation, a
  reflection on what autograd abstracts away and why Task 17 still
  matters, and a real gotcha encountered (`CrossEntropyLoss` expecting
  raw logits + integer labels, not one-hot + softmax output).

## A note on the results and the environment

Every number in this notebook came from actually running the code -
including catching and rewriting the C.7 hyperparameter interpretation
after the real results turned out more interesting (and different) than
the first draft assumed. Getting PyTorch itself importable in this
sandbox required some real troubleshooting: the default `pip install
torch` on Linux pulls several GB of CUDA runtime dependencies that
didn't fit this environment's disk quota, and PyTorch's official
CPU-only wheel index isn't network-reachable here - resolved by pinning
`torch==2.5.1` specifically (a version whose standard CUDA-enabled wheel
still fit, and which supports NumPy 2.x, unlike the first version tried).
This has no effect on the notebook's outputs, only on how it got set up.
