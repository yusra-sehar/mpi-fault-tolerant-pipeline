# Research plan

## Objective
Evaluate MPI task scheduling, application-level recovery, and replicated result storage.

## Experiments
Compare sequential processing, static MPI scheduling, dynamic MPI scheduling, dynamic scheduling with task retry, and replicated storage. Use identical workloads and repeated runs. Report execution time, throughput, speedup, recovery latency and completion rate.

## Dataset
Candidate: Google cluster traces (https://github.com/google/cluster-data). Inspect schema, license and workload suitability before selection. Optional ML prediction requires a valid target and leakage-safe split.

## Limitations
Simulated task failures are not equivalent to MPI rank crashes. Single-host replicas do not establish machine-level fault tolerance. No experimental results yet.
