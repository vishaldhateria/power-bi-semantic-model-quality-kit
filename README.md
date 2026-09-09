# Power BI Semantic Model Quality Kit

> **NOT APPROVED FOR PUBLIC RELEASE — local review candidate using fictional data.**

A vendor-neutral, runnable quality gate for semantic models, demonstrated with a synthetic star schema. It validates key integrity, metric governance, row-level security test matrices, freshness, and source-to-model reconciliation.

## Why vendor-neutral

Quality contracts should remain useful when storage or visualization technology changes. The model contract uses plain JSON and CSV. Power BI teams can map its metric definitions to governed DAX measures, relationships to the semantic model, RLS combinations to role tests, and freshness/reconciliation results to refresh gates. See `docs/quality-model.md`.

## Quick start

```bash
uv sync --extra dev
uv run pytest -q
uv run ruff check .
uv run mypy
uv run power-quality --contract examples/model_contract.json --data examples/data --assignments examples/rls_assignments.csv --as-of 2026-01-03T00:00:00Z --output outputs/quality.json
```

The fixture deliberately contains one orphan relationship, one unauthorized RLS assignment, stale data, and a reconciliation difference of 5.0 so the report demonstrates findings rather than presenting a cosmetically perfect model.

## Acceptance criteria

- Dimension keys are unique and fact foreign keys resolve.
- Every metric has a definition, owner, and version.
- RLS assignments match an explicit role-region matrix.
- Freshness is evaluated at a supplied deterministic time.
- Reconciliation reports expected, actual, and difference.

This is an educational reference using synthetic data; it is not a Power BI certification tool or production benchmark.
