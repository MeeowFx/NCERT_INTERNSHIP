# Task 25 - Sequence Modeling: RNN/LSTM Fundamentals & Text Classification

PKCERT AI & Software Development Internship. 100 marks. Seed 42.

## Contents
- `Task25_Sequence_RNN_LSTM_TextClassification.ipynb` - notebook, 31 cells.
- `requirements.txt`

## Run
```bash
pip install -r requirements.txt
jupyter notebook Task25_Sequence_RNN_LSTM_TextClassification.ipynb
```

## What's inside
- **Part A:** formal definition of what distinguishes sequential from i.i.d. tabular data;
  vanilla RNN recurrence derived in matrix form; the vanishing/exploding gradient problem
  derived via the repeated-Jacobian-product argument from BPTT; the $W_{hh}$ gradient
  derivation showing why long-range dependencies are hard. Backed by an executed empirical
  demo: gradient norm drops **~11 orders of magnitude** over 30 steps in the vanishing
  regime vs. staying large in the exploding regime - real numbers from an actual unrolled
  RNN, not asserted.
- **Part B:** full LSTM gate equations derived, with the specific mathematical argument for
  why the additive, gated cell-state path (`∂c_t/∂c_{t-1} = diag(f_t)`) mitigates vanishing
  gradients relative to the vanilla RNN's multiplicative path from Part A. A from-scratch
  NumPy LSTM cell (forward + backward), verified against centered numerical differentiation
  - worst-case relative error **1.144e-10** across every weight, bias, and upstream gradient.
  A complete, correct cross-check against `torch.nn.LSTMCell` (repacking this notebook's
  per-gate weights into torch's packed `[i,f,g,o]` layout) - code-complete but unexecuted
  here per the environment note above. LSTM-vs-GRU comparison grounded in parameter count
  (`4H(D+H+1)` vs `3H(D+H+1)`, 25% fewer in GRU) and the structural difference in gating.
- **Part C:** SMS Spam Collection (not used in prior tasks), justified given the
  sequence-modeling focus. Full preprocessing pipeline (tokenization, train-only vocabulary,
  fixed-length padding). Trainable-from-scratch embeddings (justified: small single-domain
  vocabulary, no external dependency needed). LSTM/bi-LSTM classifier with tracked
  loss/accuracy curves, evaluated via accuracy/precision/recall/F1/confusion matrix. A
  controlled ablation (unidirectional vs. bidirectional, everything else held fixed).
  Overfitting diagnosis via the loss curves, mitigated with dropout + early stopping
  (best-val-loss weight restoration) - same two techniques Task 21 found most effective,
  now applied to a recurrent architecture. All code-complete, guarded to run cleanly here
  and produce real numbers once PyTorch/the dataset are available.
- **Part D:** model-saving code (state_dict + vocab pickle), full pipeline summary, an
  ablation-results table template to fill in from the real C.5 run, two real implementation
  challenges (packing weights into `nn.LSTMCell`'s layout; scoping the single-step backward
  pass so it's directly chainable into full BPTT) with their actual resolutions, and a
  grounded LSTM-vs-attention limitations discussion (sequential computation, effective
  context length, interpretability - and where LSTMs' smaller footprint still wins on a
  dataset this size).

