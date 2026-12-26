# E3 analysis (H3): paired success vs control, CRN

Margins: |dF_lock| < 0.05, |dlog t90| < 0.15. delta = success - comparator. Holm within (comparator, metric) family. t90 evaluable only if censored fraction <= 5% in both arms (log(t90+1), censored set to T = lower bound).

## success vs neutral_matched: **INCONCLUSIVE**

| env | alpha | beta | F_lock succ | F_lock cmp | dF_lock [95% CI] | status | dF_ok (expl.) | cens succ/cmp | dlog t90 [95% CI] | status |
|---|---|---|---|---|---|---|---|---|---|---|
| evenly spaced | 0.1 | 0.005 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.024 | 0.01/0.02 | -0.035 [-0.044, -0.026] | equivalent |
| evenly spaced | 0.1 | 0.01 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.025 | 0.00/0.00 | -0.037 [-0.045, -0.029] | equivalent |
| evenly spaced | 0.1 | 0.02 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.018 | 0.00/0.00 | -0.031 [-0.039, -0.023] | equivalent |
| near one | 0.1 | 0.005 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.032 | 0.12/0.19 | -0.040 [-0.053, -0.028] | not evaluable |
| near one | 0.1 | 0.01 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.022 | 0.00/0.01 | -0.032 [-0.043, -0.022] | equivalent |
| near one | 0.1 | 0.02 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.025 | 0.00/0.00 | -0.055 [-0.068, -0.043] | equivalent |
| near zero | 0.1 | 0.005 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.010 | 0.00/0.00 | -0.019 [-0.023, -0.015] | equivalent |
| near zero | 0.1 | 0.01 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.009 | 0.00/0.00 | -0.023 [-0.027, -0.019] | equivalent |
| near zero | 0.1 | 0.02 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.012 | 0.00/0.00 | -0.022 [-0.026, -0.018] | equivalent |

## success vs anti: **DIFFERS**

| env | alpha | beta | F_lock succ | F_lock cmp | dF_lock [95% CI] | status | dF_ok (expl.) | cens succ/cmp | dlog t90 [95% CI] | status |
|---|---|---|---|---|---|---|---|---|---|---|
| evenly spaced | 0.1 | 0.005 | 0.000 | 0.008 | -0.0079 [-0.0090, -0.0070] | equivalent | +0.154 | 0.01/0.82 | -0.299 [-0.315, -0.283] | not evaluable |
| evenly spaced | 0.1 | 0.01 | 0.000 | 0.000 | -0.0000 [-0.0001, +0.0000] | equivalent | +0.133 | 0.00/0.08 | -0.328 [-0.345, -0.310] | not evaluable |
| evenly spaced | 0.1 | 0.02 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.101 | 0.00/0.01 | -0.250 [-0.268, -0.232] | beyond margin |
| near one | 0.1 | 0.005 | 0.000 | 0.306 | -0.3057 [-0.3119, -0.2995] | beyond margin | +0.385 | 0.12/1.00 | -0.206 [-0.226, -0.185] | not evaluable |
| near one | 0.1 | 0.01 | 0.000 | 0.150 | -0.1503 [-0.1560, -0.1448] | beyond margin | +0.435 | 0.00/1.00 | -0.451 [-0.472, -0.429] | not evaluable |
| near one | 0.1 | 0.02 | 0.000 | 0.034 | -0.0341 [-0.0365, -0.0315] | equivalent | +0.462 | 0.00/1.00 | -0.610 [-0.633, -0.588] | not evaluable |
| near zero | 0.1 | 0.005 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | -0.012 | 0.00/0.00 | +0.069 [+0.061, +0.077] | equivalent |
| near zero | 0.1 | 0.01 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | -0.000 | 0.00/0.00 | +0.032 [+0.025, +0.038] | equivalent |
| near zero | 0.1 | 0.02 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.011 | 0.00/0.00 | +0.002 [-0.004, +0.008] | equivalent |

