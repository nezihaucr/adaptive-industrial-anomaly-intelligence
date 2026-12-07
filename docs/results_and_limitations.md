# Results and Limitations

## 1. Fair comparison

All methods in this comparison are evaluated on the same stratified 60% holdout split of the official MVTec AD test images (random state 42).

| Method | Image AUROC | Image AP | Pixel AUROC | Pixel AP |
|---|---:|---:|---:|---:|
| Baseline: Layer 12 + Max | 0.96004 | 0.96971 | 0.94479 | 0.47662 |
| AFA + Max | 0.91173 | 0.95160 | 0.96201 | 0.53615 |
| AFA + Top-K 2% | **0.97328** | **0.98710** | **0.96201** | **0.53615** |

### Change relative to baseline

| Method | Image AUROC | Image AP | Pixel AUROC | Pixel AP |
|---|---:|---:|---:|---:|
| AFA + Max | -0.04831 | -0.01811 | +0.01722 | +0.05953 |
| AFA + Top-K 2% | +0.01324 | +0.01739 | +0.01722 | +0.05953 |

AFA with Max pooling improves pixel-level localization metrics but reduces image-level metrics relative to the baseline. Replacing Max with Top-K improves image-level results while leaving the anomaly maps and pixel-level metrics unchanged.

## 2. Ablation study

The ablation compares five configurations on the same stratified 60% holdout. Shared memory sample indices from the existing baseline memory bank are used.

| Configuration | Image AUROC | Image AP | Pixel AUROC | Pixel AP |
|---|---:|---:|---:|---:|
| Layer 12 + Max | 0.96004 | 0.96971 | 0.94479 | 0.47662 |
| Equal fusion + Max | 0.90337 | 0.94890 | 0.96145 | 0.53454 |
| Equal fusion + Top-K | 0.96211 | 0.98135 | 0.96145 | 0.53454 |
| Adaptive fusion + Max | 0.91031 | 0.95322 | 0.96201 | 0.53283 |
| Adaptive fusion + Top-K | **0.96596** | **0.98389** | **0.96201** | **0.53283** |

### Component contributions

- Adaptive fusion versus equal fusion with Max: Image AUROC +0.00694; Image AP +0.00432; Pixel AUROC +0.00056; Pixel AP -0.00171.
- Top-K effect with equal fusion: Image AUROC +0.05873; Image AP +0.03245; pixel metrics unchanged.
- Top-K effect with adaptive fusion: Image AUROC +0.05565; Image AP +0.03066; pixel metrics unchanged.
- Adaptive fusion + Top-K versus Layer 12 + Max: Image AUROC +0.00592; Image AP +0.01418; Pixel AUROC +0.01722; Pixel AP +0.05621.

Within the tested configurations, adaptive fusion combined with Top-K achieves the strongest macro averages across all four reported metrics. The contribution of adaptive weighting alone is smaller than the contribution of changing image-level pooling.

## 3. Top-K selection

The Top-K fraction is selected using the mean of macro Image AUROC and macro Image AP on the 40% validation partition.

| Top-K fraction | Validation Image AUROC | Validation Image AP | Selection score |
|---:|---:|---:|---:|
| 1% | 0.97555 | 0.98331 | 0.97943 |
| 2% | 0.97553 | 0.98484 | **0.98018** |
| 5% | 0.97197 | 0.98540 | 0.97869 |
| 10% | 0.96371 | 0.98248 | 0.97310 |
| 20% | 0.95137 | 0.97764 | 0.96451 |
| 50% | 0.92051 | 0.96333 | 0.94192 |
| 100% | 0.89568 | 0.95245 | 0.92406 |

The selected fraction is 2%, corresponding to 28 patches out of 1,369.

On the 60% internal holdout:
- Max Image AUROC: 0.91173
- Top-K Image AUROC: 0.97328
- Max Image AP: 0.95160
- Top-K Image AP: 0.98710

## 4. Additional full-test AFA result

An earlier AFA evaluation over the full official test split produced the following macro results:

| Metric | AFA full-test result |
|---|---:|
| Image AUROC | 0.91507 |
| Image AP | 0.95277 |
| Pixel AUROC | 0.96145 |
| Pixel AP | 0.52982 |

This result uses a different evaluation protocol from the internal holdout comparison. It must not be mixed into the holdout comparison table or directly compared as if both evaluations used identical test subsets and selection procedures.

## 5. Interpretation

The experiments suggest:
1. Multi-layer fusion can improve pixel-level anomaly localization compared with the final-layer baseline.
2. Adaptive reliability weighting provides a modest improvement over equal fusion in the tested ablation.
3. Top-K aggregation substantially improves image-level anomaly scoring in these experiments.
4. The combination of adaptive fusion and Top-K is the strongest tested configuration by macro average on the internal holdout.

These are findings for the tested setup, not evidence that the method is universally superior across all categories or datasets.

## 6. Limitations and reporting cautions

- **Test-set reuse:** the Top-K fraction was selected using 40% of the official test set. The remaining 60% is an internal exploratory holdout, not an independent external test set.
- **Benchmark status:** results must not be presented as official MVTec AD benchmark scores or state-of-the-art claims.
- **Adaptive weighting:** the layer weights are heuristic normal-only reliability weights, not a gradient-trained gating network.
- **Category variation:** macro averages do not imply that every category improves. Some categories remain challenging; screw is a notable weakness in the tested configurations.
- **Pooling scope:** Top-K changes image-level aggregation only. Pixel-level metrics are unchanged for the same anomaly maps.
- **Memory-bank protocol:** the fair comparison uses the same holdout images, but baseline and AFA use memory banks corresponding to their respective feature representations. The ablation controls memory sampling positions using shared sample indices.
- **Source packaging:** some modules under `src/` remain placeholders. The cached experiment artifacts and Colab workflow exist, but the project is not yet a fully modularized, one-command software package.
- **Generalization:** further evaluation on an independent dataset or a separately collected validation/test set is needed to establish broader generalization.

## 7. Dataset reference

Bergmann, P. et al. *MVTec AD — A Comprehensive Real-World Dataset for Unsupervised Anomaly Detection.* CVPR, 2019.

The dataset is distributed under CC BY-NC-SA 4.0. Check the license terms before redistribution or commercial use.
