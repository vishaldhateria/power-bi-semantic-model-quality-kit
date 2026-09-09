from pathlib import Path

from semantic_quality.cli import run


def test_cli_writes_complete_quality_report(tmp_path: Path) -> None:
    report = run(
        Path("examples/model_contract.json"),
        Path("examples/data"),
        Path("examples/rls_assignments.csv"),
        "2026-01-03T00:00:00Z",
        tmp_path / "quality.json",
    )
    assert set(report) == {"star_schema", "metrics", "rls", "freshness", "reconciliation"}
    assert (tmp_path / "quality.json").exists()
