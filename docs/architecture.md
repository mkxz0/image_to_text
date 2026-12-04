# DataClean — Architecture

## Product principles

1. Browser-first processing: parse and transform locally when the file fits available device memory.
2. Natural language is an interface to a constrained operation plan, never an unrestricted code execution surface.
3. Preview before apply: show the proposed steps, affected columns, and representative changes before mutating data.
4. Data minimization: AI planning receives only column metadata and a small, privacy-reviewed sample when enabled.
5. Explicit execution boundary: large-file server processing is a separate opt-in path with isolation, quotas, retention limits, and deletion guarantees.

## Target architecture

- **Experience:** Next.js, TypeScript, Tailwind, responsive Arabic/English UI and RTL.
- **Browser data plane:** DuckDB-WASM for analytical operations, SheetJS for Excel, PapaParse for CSV, unified tabular representation, operation history, and virtualized grid.
- **Operation catalog:** versioned, localized operation definitions with schemas, examples, tags, and deterministic handlers. Search starts with lexical matching; PostgreSQL FTS/pgvector can follow.
- **AI planner:** natural-language request to strict JSON plan. Validate every operation, parameter, column reference, and type against an allowlist. User previews and approves the plan before execution.
- **Server data plane (later):** FastAPI + Polars in isolated containers, queue-backed jobs, size/time/memory limits, automatic file deletion, and no shared execution state.
- **Platform:** PostgreSQL for accounts, recipes, catalog, and audit metadata; Redis for queues and rate limits; Cloudflare for CDN/WAF/Turnstile and optional R2 staging.
- **Observability:** Sentry for errors; privacy-conscious product analytics with explicit event schemas.

## Current repository state

The current GitHub Pages application is a static browser prototype in `index.html`. It supports local file parsing, a basic table preview, a small deterministic operation set, history, and exports. It is not yet Next.js/TypeScript, does not have a virtualized grid, and does not include AI planning or server-side file processing.

## Security requirements

- Inspect magic bytes and enforce extension/content agreement; never trust MIME or filename alone.
- Bound compressed and decompressed sizes, row/column counts, parse time, and memory.
- Reject or safely neutralize spreadsheet formula injection in exported text formats.
- Use an explicit operation allowlist and typed parameter schemas.
- Treat file contents and AI-visible samples as untrusted data, not instructions.
- Apply per-user quotas, rate limits, audit metadata without recording file contents, and automatic deletion for server jobs.
- Keep secrets server-side; never expose AI provider keys in browser code.
