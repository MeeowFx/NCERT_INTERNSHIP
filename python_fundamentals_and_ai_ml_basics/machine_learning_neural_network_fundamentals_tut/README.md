# Task 17 - Neural Network Fundamentals

PKCERT AI & Software Development Internship. 100 marks. NumPy-only
(no PyTorch/TensorFlow/Keras for core computation, per the task brief).

## Contents
- `Task17_Neural_Network_Fundamentals.ipynb` - executed notebook.
- `penguins.csv` - dataset for Part C.
- `requirements.txt`

## Run
```bash
pip install -r requirements.txt
jupyter notebook Task17_Neural_Network_Fundamentals.ipynb
```

## What's inside
- **Part A:** perceptron from scratch, trained on Iris (setosa vs.
  versicolor), decision boundary evolution over epochs, XOR failure
  demonstration, perceptron-vs-logistic-regression relationship.
- **Part B:** Sigmoid/Tanh/ReLU/Leaky ReLU/Softmax + derivatives from
  scratch, plotted, with vanishing-gradient and dying-ReLU explanations
  grounded in the actual derivative plots.
- **Part C:** Palmer Penguins (new dataset, distinct from Part A and
  every earlier task) - full forward/backprop derivation in matrix form,
  from-scratch implementation, **verified correct via numerical gradient
  checking (agreement to ~1e-11)**, trained with a real loss curve,
  evaluated (accuracy/precision/recall/F1/confusion matrix), compared
  against a scikit-learn `MLPClassifier` baseline, and a learning-rate
  hyperparameter sweep.
- **Part D:** parameters saved/reloaded via pickle, pipeline summary,
  hyperparameter findings, challenges faced (getting the softmax +
  cross-entropy gradient right, a silent shape-mismatch bug caught only
  by the numerical gradient check), and limitations of a manual MLP.

Notebook ran end-to-end with zero errors; every metric quoted in the
markdown cells was verified against the notebook's own executed output.
