from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .core import ModelQualityChecker, load_contract


def run(contract: Path, data: Path, assignments: Path, as_of: str, output: Path) -> dict[str, Any]:
    report = ModelQualityChecker(load_contract(contract)).run(data, assignments, as_of)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n")
    return report


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate a semantic model quality contract")
    parser.add_argument("--contract", type=Path, required=True)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--assignments", type=Path, required=True)
    parser.add_argument("--as-of", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    run(args.contract, args.data, args.assignments, args.as_of, args.output)


if __name__ == "__main__":
    main()
