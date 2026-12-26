# E3 analysis (H3): paired success vs control, CRN

Margins: |dF_lock| < 0.05, |dlog t90| < 0.15. delta = success - comparator. Holm within (comparator, metric) family. t90 evaluable only if censored fraction <= 5% in both arms (log(t90+1), censored set to T = lower bound).

## success vs neutral_matched: **H3 SUPPORTED**

| env | alpha | beta | F_lock succ | F_lock cmp | dF_lock [95% CI] | status | dF_ok (expl.) | cens succ/cmp | dlog t90 [95% CI] | status |
|---|---|---|---|---|---|---|---|---|---|---|
| near one | 0.1 | 0.05 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.000 | 0.00/0.00 | -0.046 [-0.056, -0.037] | equivalent |
| near one | 0.1 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.001 | 0.00/0.00 | -0.047 [-0.058, -0.037] | equivalent |

## success vs anti: **DIFFERS**

| env | alpha | beta | F_lock succ | F_lock cmp | dF_lock [95% CI] | status | dF_ok (expl.) | cens succ/cmp | dlog t90 [95% CI] | status |
|---|---|---|---|---|---|---|---|---|---|---|
| near one | 0.1 | 0.05 | 0.000 | 0.000 | -0.0002 [-0.0003, -0.0000] | equivalent | +0.108 | 0.00/0.01 | -0.865 [-0.896, -0.833] | beyond margin |
| near one | 0.1 | 0.2 | 0.000 | 0.000 | +0.0000 [+0.0000, +0.0000] | equivalent | +0.080 | 0.00/0.00 | -0.676 [-0.713, -0.641] | beyond margin |

