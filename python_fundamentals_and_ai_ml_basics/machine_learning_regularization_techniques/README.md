# Task 21 - Regularization Techniques in Deep Learning

PKCERT AI & Software Development Internship. 100 marks. PyTorch 2.5.1,
torchvision 0.20.1, CPU-only. Seed 42.

## Contents
- `Task21_Regularization_Techniques.ipynb` - executed notebook, zero
  errors.
- `MNIST/raw/` - dataset (reused from Task 20).
- `requirements.txt`

## Run
```bash
pip install -r requirements.txt
jupyter notebook Task21_Regularization_Techniques.ipynb
```

## What's inside
- **Part A/B:** MNIST reused from Task 20 (same split, same
  preprocessing, same architecture) so regularization technique is the
  only variable that changes between models. Baseline (no
  regularization): 97.47% test accuracy.
- **Part C:** Dropout (p=0.3): 97.68%. BatchNorm: 97.98% (best of the
  three, and the fastest/smoothest convergence). Early Stopping:
  matched baseline's 97.47% accuracy but in 11 epochs instead of 15 -
  an efficiency win, not an accuracy win, and presented as such. Full
  metrics table, validation-loss curves, and confusion matrices for all
  four models.
- **Part D:** advantages/limitations of each technique, and a
  recommendation (BatchNorm as primary, Early Stopping layered on top by
  default, Dropout added if still overfitting) grounded in the actual
  comparison rather than picking one in isolation.

## A note on the results

All four models' metrics were verified against a standalone scratch run
before being written into the notebook's narrative text, then confirmed
again against the notebook's own executed output - both runs agree
exactly (baseline 0.9747, dropout 0.9768, batchnorm 0.9798, early-stop
0.9747 @ 11 epochs), so no interpretation text needed correcting after
execution this time.
