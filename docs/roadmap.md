# DataClean — Product Roadmap

Status reflects the repository prototype at the time of this revision. A planned item is not complete until implemented and tested.

## Phase 0 — Product foundation
- [x] Reposition the repository and public page from DIOS to DataClean.
- [x] Establish browser-first privacy positioning and bilingual direction.
- [ ] Confirm product name, domain, brand, and analytics/privacy policy.
- [ ] Migrate static prototype to Next.js + TypeScript + Tailwind.
- [ ] Add ESLint, unit tests, and CI for the frontend.

## Phase 1 — Browser data core
- [x] Import CSV, TSV/TXT, JSON, XLSX, and XLS in the browser.
- [x] Normalize imported content to headers + rows.
- [x] Basic tabular preview (250 rows rendered; not virtualized).
- [x] Remove exact duplicate rows, trim whitespace, remove empty rows.
- [x] Lowercase/uppercase selected column, sort, filter, remove column.
- [x] Undo/redo, reset, CSV/XLSX/JSON export.
- [ ] Robust encoding and delimiter detection with explicit user override.
- [ ] File-signature checks, size/complexity limits, malformed-file diagnostics.
- [ ] Type inference, null profiling, missing-value and outlier insights.
- [ ] Split/merge columns, replace, regex, select columns, merge files.
- [ ] Virtualized grid and large-file browser benchmarks.
- [ ] Property-based tests and golden fixtures for all parsers/writers.

## Phase 2 — Operations Search
- [ ] Localized operation catalog with descriptions, tags, examples, and schemas.
- [ ] Search UI and deterministic operation matching.
- [ ] PostgreSQL full-text search; pgvector semantic retrieval only when useful.

## Phase 3 — AI-assisted operations
- [ ] Natural-language request to strict, versioned JSON operation plan.
- [ ] Validate plan against allowlisted operations and typed parameters.
- [ ] Preview/diff and explicit user approval before applying.
- [ ] Send schema and minimal sample only; never upload entire file for planning.
- [ ] Usage quotas, cost controls, prompt-injection defenses, and audit metadata.
- [ ] Automatic cleaning suggestions with confidence and explanation.

## Phase 4 — Accounts and recipes
- [ ] Authentication and account settings.
- [ ] Save/replay operation recipes.
- [ ] Usage history and per-user limits.

## Phase 5 — Server-side large-file processing
- [ ] FastAPI + Polars isolated worker containers and queue.
- [ ] PostgreSQL metadata, Redis queue/rate limits, optional temporary object storage.
- [ ] Strict CPU, memory, file-size, and execution-time limits.
- [ ] Automatic deletion and user-visible retention policy.

## Phase 6 — Hardening and launch
- [ ] OWASP review, upload abuse tests, formula-injection tests, and penetration test.
- [ ] Load tests, monitoring, backup/restore, privacy policy, and terms.
- [ ] Closed beta, feedback loop, and public release.

## Phase 7 — Post-launch
- [ ] PDF parsing and OCR.
- [ ] Paid plans, API access, and carefully selected advertising if appropriate.

## Explicit non-goals for the current static prototype

No AI planner, account system, recipe persistence, server-side processing, PDF/OCR, semantic search, or production-grade virtualized grid is currently implemented.
