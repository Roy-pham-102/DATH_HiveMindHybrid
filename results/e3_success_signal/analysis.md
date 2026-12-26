# E3 analysis (H3): paired success vs control, CRN

Margins: |dF_lock| < 0.05, |dlog t90| < 0.15. delta = success - comparator. Holm within (comparator, metric) family. t90 evaluable only if censored fraction <= 5% in both arms (log(t90+1), censored set to T = lower bound).

## success vs neutral_matched: **H3 SUPPORTED**

| env | alpha | beta | F_lock succ | F_lock cmp | dF_lock [95% CI] | status | dF_ok (expl.) | cens succ/cmp | dlog t90 [95% CI] | status |
|---|---|---|---|---|---|---|---|---|---|---|
| evenly spaced | 0.05 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.008 | 0.00/0.00 | -0.019 [-0.023, -0.015] | equivalent |
| evenly spaced | 0.05 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.006 | 0.00/0.00 | -0.023 [-0.028, -0.018] | equivalent |
| evenly spaced | 0.1 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.014 | 0.00/0.00 | -0.034 [-0.041, -0.027] | equivalent |
| evenly spaced | 0.1 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.024 | 0.00/0.00 | -0.041 [-0.049, -0.034] | equivalent |
| near one | 0.05 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.011 | 0.00/0.00 | -0.024 [-0.030, -0.019] | equivalent |
| near one | 0.05 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.014 | 0.00/0.00 | -0.024 [-0.031, -0.017] | equivalent |
| near one | 0.1 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.023 | 0.00/0.00 | -0.046 [-0.056, -0.037] | equivalent |
| near one | 0.1 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.050 | 0.00/0.00 | -0.047 [-0.058, -0.037] | equivalent |
| near zero | 0.05 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.006 | 0.00/0.00 | -0.010 [-0.012, -0.009] | equivalent |
| near zero | 0.05 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.004 | 0.00/0.00 | -0.015 [-0.018, -0.012] | equivalent |
| near zero | 0.1 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.010 | 0.00/0.00 | -0.022 [-0.025, -0.018] | equivalent |
| near zero | 0.1 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.010 | 0.00/0.00 | -0.030 [-0.035, -0.026] | equivalent |

## success vs anti: **DIFFERS**

| env | alpha | beta | F_lock succ | F_lock cmp | dF_lock [95% CI] | status | dF_ok (expl.) | cens succ/cmp | dlog t90 [95% CI] | status |
|---|---|---|---|---|---|---|---|---|---|---|
| evenly spaced | 0.05 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.052 | 0.00/0.00 | -0.073 [-0.080, -0.065] | equivalent |
| evenly spaced | 0.05 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.066 | 0.00/0.00 | -0.069 [-0.078, -0.060] | equivalent |
| evenly spaced | 0.1 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.086 | 0.00/0.00 | -0.179 [-0.195, -0.164] | beyond margin |
| evenly spaced | 0.1 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.109 | 0.00/0.00 | -0.162 [-0.178, -0.146] | inconclusive |
| near one | 0.05 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.168 | 0.00/0.01 | -0.319 [-0.337, -0.301] | beyond margin |
| near one | 0.05 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.269 | 0.00/0.00 | -0.271 [-0.290, -0.251] | beyond margin |
| near one | 0.1 | 0.05 | 0.000 | 0.001 | -0.0013 [-0.0016, -0.0009] | equivalent | +0.456 | 0.00/0.78 | -0.704 [-0.727, -0.683] | not evaluable |
| near one | 0.1 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.520 | 0.00/0.31 | -0.626 [-0.654, -0.596] | not evaluable |
| near zero | 0.05 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | -0.007 | 0.00/0.00 | -0.010 [-0.013, -0.007] | equivalent |
| near zero | 0.05 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | -0.000 | 0.00/0.00 | -0.019 [-0.023, -0.015] | equivalent |
| near zero | 0.1 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.005 | 0.00/0.00 | -0.017 [-0.022, -0.011] | equivalent |
| near zero | 0.1 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | -0.000 | 0.00/0.00 | -0.040 [-0.046, -0.033] | equivalent |

