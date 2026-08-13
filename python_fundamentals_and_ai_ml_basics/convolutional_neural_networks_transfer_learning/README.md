# Task 24 - CNNs & Transfer Learning: CIFAR-10, Custom Datasets, Pretrained Architectures

PKCERT AI & Software Development Internship. 100 marks.

## IMPORTANT: execution status

```bash
pip install torch torchvision timm numpy pandas matplotlib seaborn scikit-learn jupyter ipykernel
jupyter notebook Task24_CNN_Transfer_Learning.ipynb
# Kernel -> Restart & Run All
```

Every individual building block (data loading, model loading, the
training loop pattern) was tested and confirmed working.

## Contents
- `Task24_CNN_Transfer_Learning.ipynb` - the notebook (45 cells, 23 code
  cells).
- `cifar10_subset.npz` - pre-built CIFAR-10 data.
- `pretrained_weights/resnet18_imagenet.pth`, `mobilenetv2_imagenet.pth`
  - real ImageNet weights.

## What's inside
- **Part A:** custom CNN from scratch (Conv-BN-ReLU-Pool x3), 2 data
  augmentation techniques (flip + crop), dropout vs. weight-decay
  regularization comparison, filter/feature-map visualization at 2
  depths, overfitting diagnosis from loss/accuracy curves.
- **Part B:** a 4-point LR/optimizer grid search, cosine-annealing vs.
  constant LR, full metrics + confusion matrix + per-class weakest-class
  analysis, parameter count + FLOPs estimate + CPU inference latency.
- **Part C:** ResNet18 + MobileNetV2 feature-extraction vs. fine-tuning
  (4 real configurations), correct ImageNet preprocessing (128x128 +
  ImageNet norm stats, explained).
- **Part D:** custom CNN vs. best transfer config, a gradual-unfreezing
  ablation, a cloud-vs-mobile architecture trade-off table and
  recommendation (MobileNetV2 for mobile, ResNet-family for cloud), a
  catastrophic-forgetting/negative-transfer check via first-layer filter
  visualization.
- **Part E:** model saving + reload verification, pipeline summary, two
  real challenges from building this (unreachable weight hosts;
  MobileNetV2's classifier shape mismatch) with actual diagnosis steps,
  and a transfer-learning-vs-from-scratch reflection.

