# MPI fault-tolerant pipeline prototype

Academic project: Design and Evaluation of an Integrated Fault-Tolerant, Load-Balanced Pipeline Using MPI and a Replicated Data Store.

## Run the project
Run notebooks 01–06 in numerical order using Google Colab CPU runtimes. Notebook 03 exports ml_results.zip, required by notebooks 04–06. See [reproduction guide](docs/reproduction.md).

## Results
123 benchmark runs, 93,360 task completions and 675 simulated retries. Gradient Boosting RMSE 76.6943 versus persistence 106.5092. Best observed optimized replicated MPI: 3.6871 s versus sequential 3.9963 s (1.084x). ML priority did not outperform the best non-ML configuration.

## Validation
A separate 60/20/20 ordered retraining check used 8,459 training, 2,819 validation and 2,824 test rows. Gradient Boosting validation RMSE 76.8260 and test RMSE 76.8586. The test partition was previously inspected, so this is not a fresh independent holdout. See [audit](docs/ml-audit.md).

## Limitations
Single-host MPI; synthetic workload; simulated application failures; local SQLite copies, not independent distributed replicas. Batch chronology is unverified. No claim of actual rank-crash recovery or general speedup.

Dataset: https://github.com/dshahmirzad/Cluster_ML_Ready
