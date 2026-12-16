# ML audit

Original CSVs: 14,126 rows; no missing values or duplicate cluster/batch keys. All 2,824 prediction targets and persistence predictions match the cleaned dataset and lag-1 FAIL values. Test split boundaries match the notebook's ordered 80/20 split after dropping three lag rows per cluster. Recomputed original Gradient Boosting RMSE 76.694274232 and R² 0.99883620085.

Retraining: 33 lag features, within-cluster 60/20/20 split, GradientBoostingRegressor(random_state=42), nonnegative predictions. Train 8459, validation 2819, test 2824.

| Split | Model | MAE | RMSE | R² |
|---|---|---:|---:|---:|
| Validation | GB | 60.083667 | 76.825998 | 0.998830261 |
| Validation | Persistence | 86.022703 | 109.894319 | 0.997606558 |
| Test | GB | 59.756539 | 76.858553 | 0.998831210 |
| Test | Persistence | 83.581091 | 106.509221 | 0.997755464 |

The test set has already been inspected in prior work. This is a retraining robustness check, not a new independent holdout. Chronological ordering and upstream provenance remain unverified. Lagged observed values support one-step prediction only.
