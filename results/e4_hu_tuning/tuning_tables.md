# E4 Hu1/Hu2 tuning (seeds >= 10000)

## hu1

### near zero, alpha=0.1, beta=None, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 | 0.0000 | 706 | 0.00 |
| const_beta0.2 | 0.0000 | 681 | 0.00 |
| const_beta0.4 (best const) | 0.0000 | 671 | 0.00 |
| hu1_tau_frac0.2_beta0.2 | 0.0000 | 700 | 0.00 |
| hu1_tau_frac0.2_beta0.4 | 0.0000 | 683 | 0.00 |
| hu1_tau_frac0.5_beta0.2 | 0.0000 | 688 | 0.00 |
| hu1_tau_frac0.5_beta0.4 **(chosen)** | 0.0000 | 677 | 0.00 |

### evenly spaced, alpha=0.1, beta=None, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 | 0.0000 | 710 | 0.00 |
| const_beta0.2 | 0.0000 | 671 | 0.00 |
| const_beta0.4 (best const) | 0.0000 | 659 | 0.00 |
| hu1_tau_frac0.2_beta0.2 | 0.0015 | 707 | 0.00 |
| hu1_tau_frac0.2_beta0.4 | 0.0000 | 682 | 0.00 |
| hu1_tau_frac0.5_beta0.2 | 0.0000 | 678 | 0.00 |
| hu1_tau_frac0.5_beta0.4 **(chosen)** | 0.0000 | 665 | 0.00 |

### near one, alpha=0.1, beta=None, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 | 0.0000 | 712 | 0.00 |
| const_beta0.2 | 0.0000 | 671 | 0.00 |
| const_beta0.4 (best const) | 0.0000 | 651 | 0.00 |
| hu1_tau_frac0.2_beta0.2 | 0.0043 | 723 | 0.00 |
| hu1_tau_frac0.2_beta0.4 | 0.0000 | 683 | 0.00 |
| hu1_tau_frac0.5_beta0.2 | 0.0000 | 685 | 0.00 |
| hu1_tau_frac0.5_beta0.4 **(chosen)** | 0.0000 | 671 | 0.00 |

### near zero, alpha=0.05, beta=None, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 | 0.0000 | 1376 | 0.00 |
| const_beta0.2 | 0.0000 | 1367 | 0.00 |
| const_beta0.4 (best const) | 0.0000 | 1365 | 0.00 |
| hu1_tau_frac0.2_beta0.2 | 0.0000 | 1374 | 0.00 |
| hu1_tau_frac0.2_beta0.4 | 0.0000 | 1367 | 0.00 |
| hu1_tau_frac0.5_beta0.2 | 0.0000 | 1373 | 0.00 |
| hu1_tau_frac0.5_beta0.4 **(chosen)** | 0.0000 | 1365 | 0.00 |

### evenly spaced, alpha=0.05, beta=None, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 | 0.0000 | 1375 | 0.00 |
| const_beta0.2 | 0.0000 | 1356 | 0.00 |
| const_beta0.4 (best const) | 0.0000 | 1348 | 0.00 |
| hu1_tau_frac0.2_beta0.2 | 0.0000 | 1368 | 0.00 |
| hu1_tau_frac0.2_beta0.4 | 0.0000 | 1362 | 0.00 |
| hu1_tau_frac0.5_beta0.2 **(chosen)** | 0.0000 | 1358 | 0.00 |
| hu1_tau_frac0.5_beta0.4 | 0.0000 | 1360 | 0.00 |

### near one, alpha=0.05, beta=None, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 | 0.0000 | 1383 | 0.00 |
| const_beta0.2 | 0.0000 | 1349 | 0.00 |
| const_beta0.4 (best const) | 0.0000 | 1337 | 0.00 |
| hu1_tau_frac0.2_beta0.2 | 0.0000 | 1365 | 0.00 |
| hu1_tau_frac0.2_beta0.4 | 0.0000 | 1346 | 0.00 |
| hu1_tau_frac0.5_beta0.2 | 0.0000 | 1350 | 0.00 |
| hu1_tau_frac0.5_beta0.4 **(chosen)** | 0.0000 | 1341 | 0.00 |

## hu1_lowbeta

### near zero, alpha=0.1, beta=None, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 | 0.0178 | 2067 | 0.00 |
| const_beta0.001 | 0.0018 | 1489 | 0.00 |
| const_beta0.002 | 0.0000 | 1159 | 0.00 |
| const_beta0.005 | 0.0000 | 906 | 0.00 |
| const_beta0.01 | 0.0000 | 807 | 0.00 |
| const_beta0.02 (best const) | 0.0000 | 745 | 0.00 |
| hu1_tau_frac0.2_beta0.005 | 0.0161 | 1112 | 0.00 |
| hu1_tau_frac0.2_beta0.01 | 0.0033 | 901 | 0.00 |
| hu1_tau_frac0.2_beta0.02 | 0.0010 | 795 | 0.00 |
| hu1_tau_frac0.5_beta0.005 | 0.0003 | 976 | 0.00 |
| hu1_tau_frac0.5_beta0.01 | 0.0000 | 840 | 0.00 |
| hu1_tau_frac0.5_beta0.02 **(chosen)** | 0.0000 | 760 | 0.00 |

### evenly spaced, alpha=0.1, beta=None, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 | 0.1250 | 2997 | 0.98 |
| const_beta0.001 | 0.0269 | 2583 | 0.18 |
| const_beta0.002 | 0.0006 | 1689 | 0.01 |
| const_beta0.005 | 0.0000 | 1098 | 0.00 |
| const_beta0.01 | 0.0000 | 889 | 0.00 |
| const_beta0.02 (best const) | 0.0000 | 771 | 0.00 |
| hu1_tau_frac0.2_beta0.005 | 0.1075 | 2539 | 0.60 |
| hu1_tau_frac0.2_beta0.01 | 0.0405 | 1263 | 0.01 |
| hu1_tau_frac0.2_beta0.02 | 0.0092 | 883 | 0.00 |
| hu1_tau_frac0.5_beta0.005 | 0.0073 | 1305 | 0.00 |
| hu1_tau_frac0.5_beta0.01 | 0.0003 | 959 | 0.00 |
| hu1_tau_frac0.5_beta0.02 **(chosen)** | 0.0000 | 812 | 0.00 |

### near one, alpha=0.1, beta=None, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 | 0.1977 | 3000 | 1.00 |
| const_beta0.001 | 0.0561 | 2880 | 0.62 |
| const_beta0.002 | 0.0029 | 1983 | 0.00 |
| const_beta0.005 | 0.0000 | 1190 | 0.00 |
| const_beta0.01 | 0.0000 | 948 | 0.00 |
| const_beta0.02 (best const) | 0.0000 | 794 | 0.00 |
| hu1_tau_frac0.2_beta0.005 | 0.1660 | 2866 | 0.88 |
| hu1_tau_frac0.2_beta0.01 | 0.0679 | 1677 | 0.16 |
| hu1_tau_frac0.2_beta0.02 | 0.0206 | 996 | 0.00 |
| hu1_tau_frac0.5_beta0.005 | 0.0192 | 1536 | 0.02 |
| hu1_tau_frac0.5_beta0.01 | 0.0016 | 1033 | 0.00 |
| hu1_tau_frac0.5_beta0.02 **(chosen)** | 0.0000 | 832 | 0.00 |

## hu2

### near zero, alpha=0.1, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 706 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 1190 | 0.01 |
| hu2_eps0.001 | 0.0000 | 1500 | 1.00 |

### evenly spaced, alpha=0.1, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 710 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 1152 | 0.07 |
| hu2_eps0.001 | 0.0000 | 1500 | 1.00 |

### near one, alpha=0.1, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 712 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 1110 | 0.12 |
| hu2_eps0.001 | 0.0000 | 1500 | 1.00 |

### near zero, alpha=0.1, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 681 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 1131 | 0.01 |
| hu2_eps0.001 | 0.0000 | 1500 | 1.00 |

### evenly spaced, alpha=0.1, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 671 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 1056 | 0.04 |
| hu2_eps0.001 | 0.0000 | 1500 | 1.00 |

### near one, alpha=0.1, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 671 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 1011 | 0.05 |
| hu2_eps0.001 | 0.0000 | 1500 | 1.00 |

### near zero, alpha=0.05, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 1376 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 3000 | 1.00 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### evenly spaced, alpha=0.05, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 1375 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 3000 | 1.00 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### near one, alpha=0.05, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 1383 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 3000 | 1.00 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### near zero, alpha=0.05, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 1367 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 3000 | 1.00 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### evenly spaced, alpha=0.05, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 1356 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 3000 | 1.00 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### near one, alpha=0.05, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 1349 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 3000 | 1.00 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

## hu2_lowbeta

### near zero, alpha=0.1, beta=0.0005, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 (best const) | 0.0178 | 2067 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 2960 | 0.84 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### evenly spaced, alpha=0.1, beta=0.0005, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 (best const) | 0.1250 | 2997 | 0.98 |
| hu2_eps0.0001 **(chosen)** | 0.0314 | 3000 | 1.00 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### near one, alpha=0.1, beta=0.0005, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 (best const) | 0.1977 | 3000 | 1.00 |
| hu2_eps0.0001 **(chosen)** | 0.0977 | 3000 | 1.00 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### near zero, alpha=0.1, beta=0.001, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.001 (best const) | 0.0018 | 1489 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 2713 | 0.35 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### evenly spaced, alpha=0.1, beta=0.001, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.001 (best const) | 0.0269 | 2583 | 0.18 |
| hu2_eps0.0001 **(chosen)** | 0.0003 | 3000 | 1.00 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### near one, alpha=0.1, beta=0.001, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.001 (best const) | 0.0561 | 2880 | 0.62 |
| hu2_eps0.0001 **(chosen)** | 0.0243 | 3000 | 1.00 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### near zero, alpha=0.1, beta=0.002, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.002 (best const) | 0.0000 | 1159 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 2161 | 0.04 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### evenly spaced, alpha=0.1, beta=0.002, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.002 (best const) | 0.0006 | 1689 | 0.01 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 2971 | 0.93 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

### near one, alpha=0.1, beta=0.002, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.002 (best const) | 0.0029 | 1983 | 0.00 |
| hu2_eps0.0001 **(chosen)** | 0.0000 | 3000 | 1.00 |
| hu2_eps0.001 | 0.0000 | 3000 | 1.00 |

## hu2s

### near zero, alpha=0.1, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 706 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 727 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 708 | 0.00 |

### evenly spaced, alpha=0.1, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 710 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 731 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 711 | 0.00 |

### near one, alpha=0.1, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 712 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 731 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 713 | 0.00 |

### near zero, alpha=0.1, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 681 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 703 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 683 | 0.00 |

### evenly spaced, alpha=0.1, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 671 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 689 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 675 | 0.00 |

### near one, alpha=0.1, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 671 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 688 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 672 | 0.00 |

### near zero, alpha=0.05, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 1376 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 1471 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 1387 | 0.00 |

### evenly spaced, alpha=0.05, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 1375 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 1468 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 1382 | 0.00 |

### near one, alpha=0.05, beta=0.05, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 1383 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 1480 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 1387 | 0.00 |

### near zero, alpha=0.05, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 1367 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 1460 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 1377 | 0.00 |

### evenly spaced, alpha=0.05, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 1356 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 1441 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 1364 | 0.00 |

### near one, alpha=0.05, beta=0.2, horizon_c=150, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 1349 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 1429 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 1359 | 0.00 |

## hu2s_lowbeta

### near zero, alpha=0.1, beta=0.0005, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 (best const) | 0.0178 | 2067 | 0.00 |
| hu2s_eps1e-05 | 0.0141 | 2106 | 0.01 |
| hu2s_eps1e-06 **(chosen)** | 0.0177 | 2076 | 0.00 |

### evenly spaced, alpha=0.1, beta=0.0005, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 (best const) | 0.1250 | 2997 | 0.98 |
| hu2s_eps1e-05 | 0.1134 | 2999 | 0.99 |
| hu2s_eps1e-06 **(chosen)** | 0.1230 | 2995 | 0.98 |

### near one, alpha=0.1, beta=0.0005, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 (best const) | 0.1977 | 3000 | 1.00 |
| hu2s_eps1e-05 **(chosen)** | 0.1865 | 3000 | 1.00 |
| hu2s_eps1e-06 | 0.1959 | 3000 | 1.00 |

### near zero, alpha=0.1, beta=0.001, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.001 (best const) | 0.0018 | 1489 | 0.00 |
| hu2s_eps1e-05 | 0.0013 | 1542 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0017 | 1494 | 0.00 |

### evenly spaced, alpha=0.1, beta=0.001, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.001 (best const) | 0.0269 | 2583 | 0.18 |
| hu2s_eps1e-05 | 0.0254 | 2719 | 0.31 |
| hu2s_eps1e-06 **(chosen)** | 0.0261 | 2600 | 0.17 |

### near one, alpha=0.1, beta=0.001, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.001 (best const) | 0.0561 | 2880 | 0.62 |
| hu2s_eps1e-05 | 0.0558 | 2911 | 0.73 |
| hu2s_eps1e-06 **(chosen)** | 0.0556 | 2880 | 0.60 |

### near zero, alpha=0.1, beta=0.002, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.002 (best const) | 0.0000 | 1159 | 0.00 |
| hu2s_eps1e-05 | 0.0000 | 1201 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0000 | 1163 | 0.00 |

### evenly spaced, alpha=0.1, beta=0.002, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.002 (best const) | 0.0006 | 1689 | 0.01 |
| hu2s_eps1e-05 | 0.0006 | 1786 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0004 | 1696 | 0.01 |

### near one, alpha=0.1, beta=0.002, horizon_c=300, theta=0.98

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.002 (best const) | 0.0029 | 1983 | 0.00 |
| hu2s_eps1e-05 | 0.0019 | 2074 | 0.00 |
| hu2s_eps1e-06 **(chosen)** | 0.0029 | 1993 | 0.00 |

## hu2x

### near zero, alpha=0.1, beta=0.05, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 706 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 1500 | 1.00 |

### evenly spaced, alpha=0.1, beta=0.05, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 710 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 1500 | 1.00 |

### near one, alpha=0.1, beta=0.05, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 712 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 1500 | 1.00 |

### near zero, alpha=0.1, beta=0.2, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 681 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 1500 | 1.00 |

### evenly spaced, alpha=0.1, beta=0.2, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 671 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 1500 | 1.00 |

### near one, alpha=0.1, beta=0.2, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 671 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 1500 | 1.00 |

### near zero, alpha=0.05, beta=0.05, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 1376 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### evenly spaced, alpha=0.05, beta=0.05, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 1375 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### near one, alpha=0.05, beta=0.05, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.05 (best const) | 0.0000 | 1383 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### near zero, alpha=0.05, beta=0.2, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 1367 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### evenly spaced, alpha=0.05, beta=0.2, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 1356 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### near one, alpha=0.05, beta=0.2, horizon_c=150, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.2 (best const) | 0.0000 | 1349 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

## hu2x_lowbeta

### near zero, alpha=0.1, beta=0.0005, horizon_c=300, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 (best const) | 0.0279 | 2067 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### evenly spaced, alpha=0.1, beta=0.0005, horizon_c=300, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 (best const) | 0.1509 | 2997 | 0.98 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### near one, alpha=0.1, beta=0.0005, horizon_c=300, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.0005 (best const) | 0.2271 | 3000 | 1.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### near zero, alpha=0.1, beta=0.001, horizon_c=300, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.001 (best const) | 0.0037 | 1489 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### evenly spaced, alpha=0.1, beta=0.001, horizon_c=300, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.001 (best const) | 0.0408 | 2583 | 0.18 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### near one, alpha=0.1, beta=0.001, horizon_c=300, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.001 (best const) | 0.0781 | 2880 | 0.62 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### near zero, alpha=0.1, beta=0.002, horizon_c=300, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.002 (best const) | 0.0002 | 1159 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### evenly spaced, alpha=0.1, beta=0.002, horizon_c=300, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.002 (best const) | 0.0038 | 1689 | 0.01 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

### near one, alpha=0.1, beta=0.002, horizon_c=300, theta=0.9

| config | F_lock | t90 | censored |
|---|---|---|---|
| const_beta0.002 (best const) | 0.0124 | 1983 | 0.00 |
| hu2x_eps0.01 **(chosen)** | 0.0000 | 3000 | 1.00 |

