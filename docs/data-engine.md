# DataClean browser core

This module is the first reusable data-engine layer for the static prototype. It is framework-independent ES modules and can be used by a future Next.js frontend.

## API

- `normalizeTable({headers, rows}, limits?)`: validates rectangular tabular data, unique column names, dimensions, and cell length.
- `profileTable(table)`: computes per-column null ratios, inferred coarse types, cardinality/top values, and exact duplicate-row count.
- `validatePlan({version: 1, steps}, headers)`: validates a strict operation allowlist and rejects unknown parameters, columns, and arbitrary code.
- `previewPlan(table, plan)`: computes a deterministic preview and before/after row/column counts without mutating the input.
- `applyPlan(table, plan)`: runs only allowlisted deterministic transformations.
- `toSafeCsv(table)`: quotes cells and prefixes formula-like values to reduce spreadsheet formula-injection risk.

## Operation plan format

```json
{
  "version": 1,
  "steps": [
    {"op": "trim"},
    {"op": "remove_duplicates"},
    {"op": "fill_empty", "column": "email", "value": "unknown"}
  ]
}
```

Never execute code returned by a model. Parse its response as JSON, validate it with `validatePlan`, display a preview, and require explicit user approval before applying. This module does not call an AI provider and does not send data over the network.

## Limits and known gaps

Default limits are conservative application safeguards, not a guarantee against browser memory exhaustion. File signature validation, encoding detection, streaming parsing, robust XLSX archive limits, virtualized rendering, and browser performance benchmarks remain separate tasks. CSV formula mitigation is defense-in-depth and should be reviewed against target spreadsheet applications.
