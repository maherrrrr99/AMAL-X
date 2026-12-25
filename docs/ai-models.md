# AI models and evaluation

> Historical capstone scope: the [ViREx manuscript](virex-paper.md) does not establish these models as components of its evaluated MATLAB/CAN/VR loop. Offline AI metrics below must not be presented as ViREx clinical or integrated-control results.

The presentation reports two PyTorch models trained with an NVIDIA RTX 3050 / CUDA 11.8 environment. Architectures and results below are transcribed summaries from slides 15–19. No training source, model weights, raw predictions, or complete dataset citations were supplied.

## Task 1: gait-phase classification

| Item | Reported configuration |
| --- | --- |
| Purpose | Classify stance versus swing |
| Dataset | Camargo et al. (2021), 22 healthy subjects |
| Input | Four IMUs: foot, shank, thigh, trunk; 24 channels at 200 Hz |
| Preprocessing | Fourth-order Butterworth; acceleration 0.5–20 Hz, gyro 0.5–30 Hz; per-channel, per-trial z-score |
| Window | 40 samples / 200 ms, 50% overlap, majority label |
| Architecture | GaitPhaseNet: Conv1D 24→64→128, kernel 3; BatchNorm/ReLU/dropout 0.3; two stacked BiLSTM layers, 64 units/direction; FC 128→64→2 |
| Imbalance handling | Stance/swing loss weights 0.77/1.43; training-only swing jitter, scaling, time reversal |
| Evaluation | 22 LOSO folds, 21 training subjects and one held-out subject per fold |
| Reported result | Mean accuracy 87.7%; mean macro F1 0.876; highest subject accuracy AB17 92.4% |

## Task 2: locomotion activity classification

| Item | Reported configuration |
| --- | --- |
| Purpose | Walking, jogging, stair ascent, stair descent |
| Dataset | SDALLE, 9 subjects |
| Input | 8 EMG channels plus 48 IMU channels, 56 total, at stated 1259 Hz |
| Preprocessing | EMG 20–450 Hz; acceleration 0.5–20 Hz; gyro 0.5–30 Hz; per-channel/per-trial z-score; nonnumeric metadata removed |
| Window | 100 samples, approximately 79.43 ms; 50% overlap; maximum 2,000 windows/subject |
| Architecture | IntentNet: temporal Conv1D 56→64→128→256, kernel 3, dilations 1/2/4; adaptive average pooling; FC 256→64→4; dropout 0.3 |
| Training | Class-weighted cross-entropy per LOSO fold; 10 epochs; no augmentation reported |
| Evaluation | 9 LOSO folds |
| Reported result | Mean accuracy 90.9%; mean macro F1 0.901 |

## Interpretation limits

- Reported accuracy is offline classification performance, not rehabilitation benefit or safe closed-loop control performance.
- Healthy-subject gait-phase data does not establish generalization to post-stroke gait or exoskeleton-assisted gait.
- A BiLSTM processes both directions within its input window. Actual streaming latency depends on window alignment, label timing, filtering, and computation; a 200 ms window is not a measured 200 ms end-to-end latency.
- Per-trial normalization and any noncausal filtering need a defined online equivalent. Evaluation must avoid using held-out subjects or future samples to fit preprocessing.
- A 100-sample window at 1259 Hz spans about 79.43 ms. The stated three kernel-3 convolution layers with dilations 1/2/4 have a 15-sample theoretical receptive field before global pooling, assuming stride 1 and no additional temporal layers. Full-stride temporal modeling is therefore not established by the architecture summary alone.
- Classifying an activity window does not prove anticipation before a transition. Define label timing and transition lead/lag before calling it predictive intent.
- Aggregate metrics lack per-fold predictions, dispersion, confusion counts, confidence intervals, and exact dataset versions.

## Reproducibility package required

1. Full dataset citations, access instructions, licenses, checksums, and subject/trial mappings.
2. Sensor ordering, units, synchronization/resampling, label generation, and filter implementation.
3. Subject-level split manifest before windowing; normalization fitted under a declared deployment-compatible protocol.
4. Executable model/training/evaluation source, environment lockfile, seeds, optimizer, learning rate, batch size, and checkpoint policy.
5. Per-fold confusion matrices, predictions, accuracy and macro F1; subject-level summary and uncertainty.
6. Deployment export, numerical parity tests, device latency/memory measurements, and output-confidence handling.

Raw human sensor data should remain outside Git until consent, rights, and de-identification are established.

Source: [presentation](../references/AMALX.pdf), slides 15–19.
