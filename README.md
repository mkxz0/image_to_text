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

The current table is a basic preview, not yet a virtualized grid. Natural-language-to-operation planning, semantic search, accounts, recipes, server-side processing, and PDF/OCR are roadmap items, not implemented capabilities.

## Run

Open `index.html` in a modern browser or deploy the repository with GitHub Pages. The prototype loads SheetJS and PapaParse from public CDNs, so an internet connection is needed for those libraries.

## Product roadmap

See [docs/roadmap.md](docs/roadmap.md) for staged delivery and [docs/architecture.md](docs/architecture.md) for the target architecture.

## Privacy and security

The current static prototype processes selected files in the browser and does not upload their contents. This is not a security certification. Files from untrusted sources should be treated cautiously. Before adding AI or server-side processing, implement strict operation allowlists, file signature validation, archive-bomb limits, formula-injection-safe exports, request quotas, and prompt-injection-resistant planning. Never send full files to an AI provider when a small schema/sample is sufficient.

## Deployment boundary

GitHub Pages serves only the static frontend. FastAPI/Polars workers, PostgreSQL, Redis, object storage, authentication, and background jobs require separate services and are not provided by GitHub Pages.
