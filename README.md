# نَقِّ البيانات | DataClean

A bilingual, browser-first data cleaning and conversion workspace for CSV, Excel, JSON, and TXT files.

**Product direction:** describe the data operation you need in natural language, review the proposed operation, then apply it. Files should remain in the user's browser whenever practical.

## Current prototype

The GitHub Pages site is a static browser application. The current prototype supports:
- CSV, TSV, TXT, JSON, XLSX, and XLS file opening.
- Table preview (first 250 rows are rendered in this prototype).
- Remove duplicate rows, trim whitespace, remove empty rows, lowercase/uppercase a selected column, sort, filter, and remove a column.
- Undo/redo and reset to the original imported data.
- Export to CSV, XLSX, and JSON.
- Arabic/English interface toggle.
- Browser-local file processing; files are not uploaded by this static prototype.

The current table is a basic preview, not yet a virtualized grid. Natural-language-to-operation planning, semantic search, accounts, recipes, server-side processing, and PDF/OCR are not yet product-integrated capabilities.

## Reusable data engine

`src/dataclean-core.js` provides a framework-independent deterministic engine:
- Table shape, dimension, unique-column, and cell-length validation.
- Column-level data-quality profiling (missing values, coarse type inference, cardinality, top values, duplicate rows).
- Strict versioned JSON operation plans with an allowlist and typed parameter checks.
- Preview generation with before/after counts and sample output.
- Deterministic transformations: trim, empty-row removal, duplicate removal, case conversion, sorting, literal replacement, column removal, and empty-value filling.
- Quoted CSV export with spreadsheet formula-injection mitigation.

This engine is not an AI integration. Any future AI planner must return JSON only; validate it against the allowlist, display a preview, and require explicit user approval. Never execute model-generated code.

## Run and test

Open `index.html` in a modern browser or deploy with GitHub Pages. The prototype loads SheetJS and PapaParse from public CDNs, so an internet connection is needed for those libraries.

Run tests with Node.js 22+ and Python 3.12+:

```bash
node --test tests/core.test.mjs
python -m unittest discover -s tests -p "test_frontend*.py" -v
```

## Product roadmap

See [docs/roadmap.md](docs/roadmap.md), [docs/architecture.md](docs/architecture.md), and [docs/data-engine.md](docs/data-engine.md).

## Privacy and security

The static prototype processes selected files in the browser and does not upload their contents. This is not a security certification. Treat untrusted files cautiously. Before AI or server-side processing, implement strict operation allowlists, file signature validation, archive-bomb limits, formula-injection-safe exports, quotas, and prompt-injection-resistant planning. Send only minimal schema/sample data to AI when the user explicitly opts in; do not send entire files by default.

## Deployment boundary

GitHub Pages serves only the static frontend. FastAPI/Polars workers, PostgreSQL, Redis, object storage, authentication, and background jobs require separately provisioned services and secrets; they cannot run on GitHub Pages.
