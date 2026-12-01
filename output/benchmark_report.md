# Mini-Courier Planner Runtime Benchmark

| Dataset | Parcels | Stops | Bag Cap | Max Value | Route Cost | Sort (ms) | 0/1 DP (ms) | Routing (ms) | Avg Total (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| small | 6 | 5 | 13 | 306 | 71.0 | 0.0019 | 0.0127 | 0.0260 | 0.0410 |
| medium | 20 | 12 | 53 | 881 | 83.0 | 0.0125 | 0.1851 | 0.1223 | 0.3211 |
| large | 50 | 25 | 145 | 2036 | 204.0 | 0.0334 | 1.9263 | 1.2558 | 3.2178 |
| xlarge (100p, 40n) | 100 | 40 | 288 | 4180 | 325.0 | 0.0283 | 5.0481 | 1.9125 | 6.9900 |

## Total Runtime Visual Comparison
```text
small                | # 0.0410 ms
medium               | # 0.3211 ms
large                | ########### 3.2178 ms
xlarge (100p, 40n)   | ######################## 6.9900 ms
```
