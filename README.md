# Adaptive Industrial Anomaly Intelligence (AFA-Net)

An industrial visual anomaly detection and localization project based on frozen DINOv2 representations, multi-layer feature fusion, and k-nearest-neighbor anomaly scoring.

## Overview

This project investigates whether combining intermediate representations from a pretrained DINOv2 model can improve industrial anomaly localization on the MVTec AD dataset.

The proposed pipeline:
1. Extracts patch-level representations from multiple DINOv2 layers.
2. Estimates category-specific layer reliability using normal training data.
3. Fuses the layer representations using adaptive weights.
4. Builds a normal-feature memory bank.
5. Computes patch-level anomaly maps using Euclidean 1-NN distances.
6. Aggregates patch scores into image-level anomaly scores using Max or Top-K pooling.

The backbone is frozen. The adaptive weights are heuristic normal-only reliability weights, not parameters learned by a gradient-trained gating network.

## Dataset

- Dataset: MVTec AD
- Categories: 15 industrial object and texture categories
- Training: normal (good) samples
- Testing: normal and anomalous samples with pixel-level masks
- Input resolution: 518 × 518
- Patch grid: 37 × 37 (1,369 patches per image)

The dataset is provided under CC BY-NC-SA 4.0. Refer to the dataset's license before redistribution or commercial use.

## Main method

- Backbone: DINOv2 ViT-B/14, frozen
- Feature layers: layer_3, layer_6, layer_9, layer_12
- Feature dimension: 768
- Feature storage: FP16
- Anomaly scoring: Euclidean 1-nearest-neighbor distance
- Memory bank: sampled normal patch features
- Image-level aggregation: Max pooling and Top-K pooling

Top-K uses the highest-scoring 2% of patch scores (28 patches on a 37 × 37 grid).

## Main result

Exploratory internal holdout comparison:

| Method | Image AUROC | Image AP | Pixel AUROC | Pixel AP |
|---|---:|---:|---:|---:|
| Layer 12 + Max (baseline) | 0.9600 | 0.9697 | 0.9448 | 0.4766 |
| AFA + Max | 0.9117 | 0.9516 | 0.9620 | 0.5362 |
| AFA + Top-K 2% | **0.9733** | **0.9871** | **0.9620** | **0.5362** |

The holdout is a stratified 60% split of the official test images, with random state 42. The Top-K fraction was selected using the other 40% of those test images. These are exploratory internal results, not official MVTec AD benchmark scores or results on an independent external test set.

See [docs/results_and_limitations.md](docs/results_and_limitations.md) for the full comparison, ablation study, and limitations.

## Repository structure

```text
Adaptive-Industrial-Anomaly-Intelligence/
├── afa_adaptive_weights/
├── afa_fusion_results/
├── evaluation/
├── experiments/
│   ├── ablation_study/
│   ├── fair_comparison/
│   ├── knn_ablation/
│   ├── spatial_ablation/
│   └── topk_pooling/
├── notebooks/
│   └── 01_dataset_exploration.ipynb
├── src/
│   ├── baselines/
│   ├── data/
│   ├── evaluation/
│   └── utils/
├── docs/
├── .gitignore
└── README.md
```

Large cached feature tensors and memory banks are intentionally excluded from GitHub. They are required for rerunning the cached-feature experiments and are retained separately.

Note: some modules under `src/` are currently scaffolding/placeholders and are not a complete executable implementation of the full pipeline. `src/data/inspection.py` contains the implemented dataset inspection utilities. The experiments were executed through the Colab workflow; this repository is not yet a fully packaged command-line application.

## Reproducibility notes

- Holdout split: stratified, 60%, random state 42.
- Patch grid: 37 × 37.
- Distance metric: Euclidean 1-NN.
- Top-K fraction: 2%, selected using the 40% validation partition.
- The ablation study uses shared memory sample indices from the existing baseline memory bank to control the memory sampling positions across feature representations.

See the methodology and results documents for protocol details and caveats.

## Dataset reference

Bergmann, P. et al. *MVTec AD — A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection.* CVPR, 2019.
