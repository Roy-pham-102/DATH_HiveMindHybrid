# HiveMind-Hybrid

Does imitation coupling act as variance reduction (an "effective batch size" B_eff)
against lock-in of Cross-Learning populations? Baseline: `update_policy_hybrid` of
[HiveMindRL](../HiveMindRL), re-implemented as a vectorised, reproducible simulator.

Docs: `docs/02_weakness_analysis.md` (why) · `docs/03_experiment_plan.md` (plan) ·
`docs/04a_scaffold_and_e0.md` (status).

## Install

Local (Python >= 3.10):

    uv venv .venv && source .venv/bin/activate
    uv pip install -e ".[dev]"

Colab: torch is preinstalled, so do **not** install requirements from the old repo.

    !git clone <this repo> && cd HiveMind-Hybrid
    !pip install -q -e . tensorboard pyyaml

## Run an experiment

    python scripts/run.py configs/experiments/e0_reproduce.yaml   # one YAML = one experiment
    python scripts/check_e0.py                                    # E0 gate (non-zero exit on failure)
    tensorboard --logdir runs                                     # curves + HPARAMS

Finished configurations (same config hash) are skipped, so an interrupted session can be
restarted. `--force` recomputes, `--only NAME ...` selects configs, `--device cpu|cuda`.

## Where things go

    runs/<exp_id>/<name>__<hash>/            TensorBoard events
    results/<exp_id>/<name>__<hash>/         config.yaml  meta.json  metrics.json
                                             per_run.npz  curves.npz
    results/<exp_id>/summary.csv             one row per configuration

`per_run.npz` keeps the per-run metrics so any statistic or paired test can be recomputed
without re-simulating. `meta.json` records git sha, library versions and device.

## Add a new rule (Open/Closed)

1. Subclass `CouplingRule` / `RLRule` / `PartnerSampler` / `Schedule`.
2. Decorate with `@COUPLINGS.register("my_rule")` (etc.) and import it in the package `__init__`.
3. Use `coupling: {name: my_rule, params: {...}}` in a YAML. `Population` is untouched.

## Develop

    pytest -q          # unit + invariant tests
    ruff check . && ruff format --check .
