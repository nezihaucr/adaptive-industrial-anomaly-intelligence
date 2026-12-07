# Methodology

## 1. Dataset and task

The experiments use the 15-category MVTec AD dataset. The training split contains normal ("good") samples, while the test split contains normal and anomalous images with corresponding pixel-level ground-truth masks.

The task is evaluated at two levels:
- Image-level anomaly detection: assign an anomaly score to each image.
- Pixel-level anomaly localization: produce an anomaly score map for each image.

## 2. Frozen DINOv2 feature extraction

A pretrained DINOv2 ViT-B/14 backbone is used as a frozen feature extractor.

Images are resized to 518 × 518 and normalized using ImageNet mean and standard deviation. Intermediate representations are extracted from layers 3, 6, 9, and 12.

For each selected layer:
- Patch grid: 37 × 37
- Number of patch tokens: 1,369
- Embedding dimension: 768
- Stored feature precision: FP16

The feature extraction stage is cached. Subsequent experiments operate on these stored representations rather than repeatedly extracting backbone features.

## 3. Layer-wise baseline

The single-layer baseline uses final-layer (layer 12) patch representations and a normal-feature memory bank.

For each test patch, the Euclidean distance to its nearest memory-bank feature is computed. The resulting distances form a 37 × 37 anomaly map.

The baseline image-level score uses the maximum patch anomaly score.

## 4. Adaptive multi-layer fusion

The AFA approach combines patch representations from layers 3, 6, 9, and 12.

Before fusion, layer features are normalized at patch level. Category-specific reliability weights are estimated using normal training data and a normal-only validation procedure. The weights are then used to combine the layer representations, followed by feature renormalization.

The weighting procedure is a heuristic normal-only adaptive reliability method. It is not a gradient-trained neural gating network and should not be described as a learned attention module.

The fused normal features are used to construct a memory bank. Test patch anomaly scores are computed using Euclidean 1-NN distances to that bank.

## 5. Memory bank

The experiments use sampled normal patch features to form memory banks. The AFA pipeline samples from the fused feature representation; the single-layer baseline uses its final-layer representation.

For the controlled ablation study, shared sample indices from the existing baseline memory bank are used across the compared feature representations. This controls the selected patch positions when comparing feature fusion variants.

The fair comparison uses the same holdout images for the evaluated methods, but the baseline and AFA representations use their corresponding memory banks.

## 6. Image-level score aggregation

Two aggregation strategies are compared:

- **Max pooling:** the maximum patch anomaly score is used as the image-level anomaly score.
- **Top-K pooling:** the mean of the highest-scoring 2% of patch scores is used.

A 37 × 37 map contains 1,369 patch scores. At 2%, Top-K therefore uses 28 patches.

Top-K changes only the image-level aggregation. It does not modify the anomaly map, so pixel-level metrics remain unchanged between Max and Top-K for the same feature representation.

## 7. Evaluation metrics

The experiments report:
- Image AUROC
- Image Average Precision (Image AP)
- Pixel AUROC
- Pixel Average Precision (Pixel AP)

Metrics are macro-averaged across the 15 categories unless otherwise stated.

Ground-truth masks are resized to the 37 × 37 patch grid using nearest-neighbor interpolation for pixel-level evaluation.

## 8. Experimental split

The fair comparison and ablation use a stratified 60% holdout split from the official MVTec AD test images, with random state 42.

The Top-K selection experiment first uses a stratified 40% partition to select the pooling fraction. The remaining 60% is used as an internal holdout.

Because the selection partition is drawn from the official test set, the resulting holdout is exploratory and should not be interpreted as an independent external test set or an official benchmark evaluation.
