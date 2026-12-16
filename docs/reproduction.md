# Reproduction guide

1. Run notebooks 01 and 02 to inspect and clean the upstream Cluster_ML_Ready dataset.
2. Run notebook 03 to produce ml_results.zip. Models use lagged event counts and an ordered within-cluster split. Batch order is not verified as chronological.
3. Upload ml_results.zip to notebook 04, 05 and 06 separately. Use CPU runtimes with Open MPI and mpi4py. Save each exported ZIP.
4. Compare results using medians across three trials; timing varies with CPU allocation. Verify output digests within each workload and experiment.

## Verified artifact inventory
Original uploaded CSVs contain 14,126 cleaned rows, 2,824 prediction rows, 18 initial MPI trials, 84 scalability trials and 21 optimization trials. Total 93,360 task completions and 675 simulated retries. No duplicate cluster/batch keys or missing cleaned values. Digests match within each experiment and workload.

## Scope
Synthetic CPU workload derived from event counts, single-host MPI, deterministic task retries, two local SQLite copies and local restoration. ML-guided priority did not outperform the best non-ML configuration. No demonstrated rank-crash or multi-host fault tolerance. Independent ML model selection and chronological provenance remain open.

## Source
https://github.com/dshahmirzad/Cluster_ML_Ready
