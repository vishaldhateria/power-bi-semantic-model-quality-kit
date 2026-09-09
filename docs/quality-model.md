# Semantic model quality model

The contract separates business meaning from a specific BI engine. It declares fact grain, dimension keys, relationships, metrics, ownership, semantic versions, row-level access combinations, freshness expectations, and reconciliation controls.

## Power BI applicability

The checks can run before deployment or refresh of a Power BI semantic model. Contract metrics can be mapped to governed DAX measures; relationships map to model relationships; the RLS matrix supplies test cases for roles; freshness can be compared with refresh history; reconciliation can be compared with measures queried from the deployed model. The kit does not require Power BI APIs and does not claim to validate every DAX or engine behavior.

## Versioning

Use semantic versions for the model and each metric. Increment major versions for changed meaning or grain, minor versions for backward-compatible dimensions or measures, and patch versions for documentation or non-semantic corrections. Every metric requires an accountable owner.
