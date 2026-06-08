#!/usr/bin/env python3
"""CLI for DS-STAR runtime."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

_DS_STAR_ROOT = Path(__file__).resolve().parent
if str(_DS_STAR_ROOT) not in sys.path:
    sys.path.insert(0, str(_DS_STAR_ROOT))

from pipeline import run


def _resolve_data(path_str: str) -> Path:
    path = Path(path_str)
    if not path.is_absolute():
        path = _DS_STAR_ROOT / path
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description="DS-STAR core pipeline")
    parser.add_argument("--query", "-q", required=True, help="Factoid question")
    parser.add_argument(
        "--data",
        "-d",
        action="append",
        required=True,
        help="Path to data file (repeatable)",
    )
    parser.add_argument("--model", "-m", default=None, help="LLM model override")
    parser.add_argument("--run-id", default=None, help="Custom run id")
    args = parser.parse_args()

    data_files = [_resolve_data(p) for p in args.data]
    outcome = run(
        args.query,
        data_files,
        model=args.model,
        run_id=args.run_id,
    )

    print(f"run_id: {outcome['run_id']}")
    print(f"model: {outcome['model']}")
    print("--- result ---")
    print(outcome["result"])
    print("--- plan ---")
    for i, step in enumerate(outcome["plan"], 1):
        print(f"{i}. {step}")
    print(f"artifacts: experiments/ds-star/runs/{outcome['run_id']}/")


if __name__ == "__main__":
    main()
