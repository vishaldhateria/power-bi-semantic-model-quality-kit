def checker():
    from semantic_quality.core import ModelQualityChecker, load_contract

    return ModelQualityChecker(load_contract("examples/model_contract.json"))


def test_star_schema_contract_detects_orphan_foreign_key():
    result = checker().check_star_schema("examples/data")
    assert result["orphan_foreign_keys"] == 1


def test_metrics_require_owner_version_and_expression():
    result = checker().check_metrics()
    assert result["valid"] is True
    assert result["metric_count"] == 2


def test_rls_matrix_rejects_unmapped_role_region_pair():
    result = checker().check_rls("examples/rls_assignments.csv")
    assert result["unauthorized"] == 1


def test_freshness_and_reconciliation_are_reported():
    result = checker().run(
        "examples/data", "examples/rls_assignments.csv", as_of="2026-01-03T00:00:00Z"
    )
    assert result["freshness"]["status"] == "stale"
    assert result["reconciliation"]["difference"] == 5.0
