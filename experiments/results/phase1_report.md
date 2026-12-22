# Phase 1 Experimental Results (Simulated Trajectories & Permissioned Ledger)

## Experiment A — AI Model Comparison (Held-out Test Set: 300 Trajectories)

| Model | Precision | Recall | F1-Score | FPR | AUC | False Alerts/hr | Detection Delay (s) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Rule-Based | 0.3119 | 1.0000 | 0.4755 | 0.6466 | 0.7866 | 19.40 | 9.71 |
| Local Outlier Factor (LOF) | 0.9577 | 1.0000 | 0.9784 | 0.0129 | 1.0000 | 0.39 | 7.28 |
| Isolation Forest | 0.9577 | 1.0000 | 0.9784 | 0.0129 | 0.9999 | 0.39 | 9.34 |
| Geo-fencing + Isolation Forest | 0.9577 | 1.0000 | 0.9784 | 0.0129 | 0.9999 | 0.39 | 9.41 |

## Experiment B — GPS Accuracy & Reliability (Geo-fencing + Isolation Forest)

| GPS Condition | Missed Detections (FN) | False Alerts (FP) | Precision | Recall | F1-Score | False Alerts/hr |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 2m GPS error | 0 | 28 | 0.6627 | 1.0000 | 0.7971 | 5.79 |
| 5m GPS error | 2 | 2 | 0.9643 | 0.9643 | 0.9643 | 0.42 |
| 10m GPS error | 7 | 45 | 0.5500 | 0.8871 | 0.6790 | 9.78 |
| 15m GPS error | 0 | 139 | 0.2404 | 1.0000 | 0.3877 | 26.73 |
| Missing GPS readings (30% dropout) | 0 | 4 | 0.9273 | 1.0000 | 0.9623 | 0.81 |
| Sudden GPS jumps (15% spike) | 0 | 154 | 0.2143 | 1.0000 | 0.3529 | 29.24 |

## Experiment C — Digital Identity Security (100 trials per case)

- Average Issuance + Ledger Anchor Latency: **0.0659 ms**
- Ledger Blocks: **202** (Chain Intact: **True**)

| Test Case | Total | Accepted | Rejected | Avg Verification Latency (ms) |
| --- | ---: | ---: | ---: | ---: |
| valid | 100 | 100 | 0 | 0.1015 |
| modified | 100 | 0 | 100 | 0.1073 |
| expired | 100 | 0 | 100 | 0.1012 |
| revoked | 100 | 0 | 100 | 0.1002 |
| invalid_issuer_signature | 100 | 0 | 100 | 0.1057 |
| replayed | 100 | 0 | 100 | 0.1007 |
