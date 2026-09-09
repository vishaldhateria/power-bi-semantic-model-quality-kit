from __future__ import annotations

import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Any


def load_contract(path: str | Path) -> dict[str, Any]:
    value = json.loads(Path(path).read_text())
    if not isinstance(value, dict):
        raise ValueError("contract must be an object")
    return value


def _rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="") as handle:
        return list(csv.DictReader(handle))


class ModelQualityChecker:
    def __init__(self, contract: dict[str, Any]) -> None:
        self.contract = contract

    def check_star_schema(self, data_dir: str | Path) -> dict[str, int]:
        root = Path(data_dir)
        dimensions = self.contract["dimensions"]
        facts = self.contract["facts"]
        keys: dict[str, set[str]] = {}
        duplicate_keys = 0
        for dim in dimensions:
            values = [row[dim["key"]] for row in _rows(root / dim["file"])]
            duplicate_keys += len(values) - len(set(values))
            keys[dim["name"]] = set(values)
        orphan = 0
        for fact in facts:
            for row in _rows(root / fact["file"]):
                for relation in fact["relationships"]:
                    orphan += row[relation["foreign_key"]] not in keys[relation["dimension"]]
        return {"duplicate_dimension_keys": duplicate_keys, "orphan_foreign_keys": orphan}

    def check_metrics(self) -> dict[str, int | bool]:
        metrics = self.contract["metrics"]
        valid = all(
            all(metric.get(field) for field in ("name", "owner", "version", "expression"))
            for metric in metrics
        )
        return {"valid": valid, "metric_count": len(metrics)}

    def check_rls(self, assignments_path: str | Path) -> dict[str, int]:
        allowed = {(item["role"], item["region"]) for item in self.contract["rls"]}
        assignments = _rows(Path(assignments_path))
        return {
            "unauthorized": sum((row["role"], row["region"]) not in allowed for row in assignments)
        }

    def check_freshness(self, data_dir: str | Path, as_of: str) -> dict[str, str | float]:
        fact = self.contract["facts"][0]
        rows = _rows(Path(data_dir) / fact["file"])
        latest = max(
            datetime.fromisoformat(row["loaded_at"].replace("Z", "+00:00")) for row in rows
        )
        age = (datetime.fromisoformat(as_of.replace("Z", "+00:00")) - latest).total_seconds() / 3600
        threshold = float(self.contract["freshness"]["max_age_hours"])
        return {"status": "fresh" if age <= threshold else "stale", "age_hours": age}

    def reconcile(self, data_dir: str | Path) -> dict[str, float]:
        fact = self.contract["facts"][0]
        rows = _rows(Path(data_dir) / fact["file"])
        actual = sum(float(row[fact["reconciliation"]["column"]]) for row in rows)
        expected = float(fact["reconciliation"]["expected_total"])
        return {"actual": actual, "expected": expected, "difference": expected - actual}

    def run(self, data_dir: str | Path, assignments_path: str | Path, as_of: str) -> dict[str, Any]:
        return {
            "star_schema": self.check_star_schema(data_dir),
            "metrics": self.check_metrics(),
            "rls": self.check_rls(assignments_path),
            "freshness": self.check_freshness(data_dir, as_of),
            "reconciliation": self.reconcile(data_dir),
        }
