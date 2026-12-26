"""Hyper-parameter search for the E4 ideas on TUNING seeds only (>= 10000).

The evaluation seeds 0-199 must never be used here (docs/03, section 3):
every entry point calls :func:`check_tuning_seeds` and refuses smaller seeds.

Example (list the plan, run nothing):
    python scripts/tune_e4.py --idea ac1 --alpha 0.1 --beta 0.2 --dry-run
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Any, Iterable, Mapping

from hivemind.config import Config

MIN_TUNING_SEED = 10_000
MAX_LOCK_INCREASE = 0.03  # non-inferiority margin on F_lock (docs/03, section 4)
ROOT = Path(__file__).resolve().parents[1]

# idea -> {dotted config key: candidate values}; cartesian product per idea.
GRIDS: dict[str, dict[str, list[Any]]] = {
    "hu1": {
        "coupling.schedule_params.tau_frac": [0.2, 0.5],
        "coupling.beta": [0.2, 0.4],
    },
    "hu2": {"constraint.params.eps": [1e-3, 3e-3, 1e-2]},
    "ac1": {
        "coupling.params.eta": [0.02, 0.05, 0.1, 0.2],
        "coupling.params.s": [3.0, 10.0, 30.0],
    },
    "ac2": {
        "rl.params.eta_b": [0.003, 0.01, 0.03],
        "rl.params.cap": [3.0, 5.0, 8.0],
    },
}

# Fixed part of each idea's config (merged before the grid values).
IDEA_BASE: dict[str, dict[str, Any]] = {
    "hu1": {"coupling.schedule": "exp_decay"},
    "hu2": {"constraint.name": "prob_floor"},
    "ac1": {"coupling.name": "fermi_ema"},
    "ac2": {"rl.name": "mcl"},
}


def check_tuning_seeds(seeds: Iterable[int]) -> list[int]:
    """Return ``seeds`` as a list, raising if any is below ``MIN_TUNING_SEED``."""
    seeds = [int(seed) for seed in seeds]
    bad = [seed for seed in seeds if seed < MIN_TUNING_SEED]
    if bad:
        raise ValueError(
            f"tuning seeds must be >= {MIN_TUNING_SEED} (0-199 are evaluation "
            f"seeds); got {bad[:5]}"
        )
    return seeds


def _set_dotted(data: dict[str, Any], key: str, value: Any) -> None:
    *parents, leaf = key.split(".")
    node = data
    for part in parents:
        node = node.setdefault(part, {})
    node[leaf] = value


def build_candidates(
    idea: str,
    alpha: float,
    beta: float,
    preset: str,
    seeds: Iterable[int],
    runs: int = 50,
    size: int = 200,
    horizon_c: float = 150.0,
) -> list[tuple[str, Config]]:
    """Expand the grid of ``idea`` x ``seeds`` into named configurations."""
    seeds = check_tuning_seeds(seeds)
    grid = GRIDS[idea]
    keys = list(grid)
    out: list[tuple[str, Config]] = []
    for values in itertools.product(*grid.values()):
        point = dict(zip(keys, values))
        for seed in seeds:
            data: dict[str, Any] = {
                "env": {"preset": preset},
                "population": {"runs": runs, "size": size},
                "rl": {"alpha": alpha},
                "coupling": {"name": "success", "beta": beta},
                "train": {"steps": None, "horizon_c": horizon_c},
                "seed": seed,
            }
            for key, value in {**IDEA_BASE[idea], **point}.items():
                _set_dotted(data, key, value)
            tag = "_".join(f"{k.split('.')[-1]}{v:g}" for k, v in point.items())
            name = f"{idea}_{tag}"
            out.append((f"{name}_s{seed}", Config.from_dict(data)))
    return out


def select_best(
    results: Mapping[str, Mapping[str, float]], baseline_f_lock: float
) -> str:
    """Pick the config with lowest t90 whose F_lock <= baseline + 3 points.

    Falls back to the lowest F_lock when no config is non-inferior.
    """
    ok = {
        name: r
        for name, r in results.items()
        if r["f_lock"] <= baseline_f_lock + MAX_LOCK_INCREASE
    }
    if ok:
        return min(ok, key=lambda name: ok[name]["t90"])
    return min(results, key=lambda name: results[name]["f_lock"])


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse the command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--idea", choices=sorted(GRIDS), required=True)
    parser.add_argument("--alpha", type=float, required=True)
    parser.add_argument("--beta", type=float, required=True)
    parser.add_argument("--preset", default="evenly spaced")
    parser.add_argument("--seeds", type=int, nargs="+", default=[MIN_TUNING_SEED])
    parser.add_argument("--runs", type=int, default=50)
    parser.add_argument("--size", type=int, default=200)
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "tune_e4")
    parser.add_argument("--dry-run", action="store_true", help="only list configs")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    """List (and optionally run) the tuning grid for one idea and one cell."""
    args = parse_args(argv)
    candidates = build_candidates(
        args.idea,
        args.alpha,
        args.beta,
        args.preset,
        args.seeds,
        runs=args.runs,
        size=args.size,
    )
    if args.dry_run:
        for name, config in candidates:
            print(name, config.hash()[:8], config.resolved_steps())
        return
    from hivemind.runner import run_config

    args.out.mkdir(parents=True, exist_ok=True)
    results = {}
    for name, config in candidates:
        summary = run_config(config).summary
        results[name] = {k: summary[k] for k in ("f_lock", "t90", "regret_auc")}
        print(name, results[name])
    path = args.out / f"{args.idea}_a{args.alpha:g}_b{args.beta:g}.json"
    path.write_text(json.dumps(results, indent=2))
    print("wrote", path)


if __name__ == "__main__":
    main()
