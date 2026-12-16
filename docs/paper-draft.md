# Design and Evaluation of an Integrated Fault-Tolerant, Load-Balanced Pipeline Using MPI and a Replicated Data Store

Yusra Sehar (B-28846), Abdullah Zubair (B-28253)

## Abstract
This study evaluates a single-host MPI prototype integrating lagged event-count regression, dynamic scheduling, adaptive batching, simulated application-level retries and local SQLite result replication. Comparisons include sequential execution, static scheduling and dynamic scheduling. The evaluation measures elapsed time, throughput, speedup, retry latency and result consistency. The prototype does not establish multi-host or MPI rank-crash tolerance.

## Introduction
Efficient workload allocation and recovery from task errors are important challenges in parallel computing. This study investigates the interaction between scheduling granularity, predicted failure counts and local result restoration.

## Related work
Candidate primary reference: Hybrid ML models for task-failure prediction on google cluster traces, DOI https://doi.org/10.1007/s00607-026-01718-w. Verify publisher metadata, dataset provenance, target definition and evaluation protocol before citing quantitative comparisons. MPI fault tolerance background: https://docs.open-mpi.org/en/v5.0.x/features/ulfm.html. Replication background: https://raft.github.io/raft.pdf. The prototype does not implement Raft or ULFM.

## Methodology
Parse cumulative event counts by cluster, difference successive batches, construct three lagged values per event type and use ordered within-cluster partitions. Compare regression models against persistence using MAE, RMSE and R². MPI workers execute synthetic CPU tasks derived from event counts. The coordinator distributes work statically or dynamically; simulated failures are retried. Adaptive batching reduces message frequency. Two local SQLite copies support restoration testing. ML priority orders tasks by predicted failure count, while injected failures are independent of prediction.

## Results
Use original exported CSVs to independently verify all numerical tables before submission. Previously reported summaries are provisional until reconciled with raw artifacts. Compare medians of three trials and report variation, output digests, recovery latency and speedup relative to the matching sequential baseline.

## Discussion and limitations
Batch order is not established as chronological. Previously inspected test data cannot serve as a fresh independent holdout. Synthetic task errors are not rank crashes. Local database copies are not independent host replicas. Shared Colab CPU allocation may affect timing. ML priority is not established to improve runtime.

## Conclusion
The prototype provides an experimental framework for studying scheduling, prediction and recovery trade-offs. Further evaluation should use verified chronological data, independent holdouts and multi-host infrastructure.
