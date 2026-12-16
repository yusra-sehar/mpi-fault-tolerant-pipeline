# Final validation

Uploaded trial CSVs were checked: 18 initial MPI runs (4,320 tasks, 135 retries), 84 scalability runs (78,540 tasks), and 21 optimization runs (10,500 tasks, 540 retries). Within each experiment and workload, all output digests match. Total: 123 runs, 93,360 task completions, 675 simulated retries.

ML dataset: 14,126 rows, 13 columns, no missing values or duplicate cluster/batch keys; 2,824 test rows. Gradient Boosting RMSE 76.6943 versus persistence 106.5092; R² 0.998836. These are exploratory held-out scores, not classification accuracy or independent final model selection. Chronological ordering and source provenance need verification.

Best observed optimization: replicated MPI batch 32, median 3.6871 s versus sequential 3.9963 s (1.08384x). ML-guided scheduling did not outperform the best non-ML configuration. Small sample sizes and shared CPU variability limit generalization. Local SQLite restoration is not multi-host replication; deterministic task errors are not MPI rank crashes. The workload is synthetic and derived from cluster event counts, not a replay of actual cluster execution.

Remaining: independent ML validation, raw artifact archival, reproducibility review, and paper. No claim of actual machine-failure tolerance.
