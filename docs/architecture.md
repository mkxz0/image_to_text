# DIOS Core — Architecture

## Decision: Hybrid modular platform

Release 1 uses a modular monolith at the API boundary, with explicit domain and adapter boundaries. This avoids premature microservice operations while keeping solver engines, decision models, persistence, integrations, and experience independently replaceable.

## Logical components

1. **Experience:** the current GitHub Pages page remains a browser prototype. Production business logic belongs behind the API.
2. **API:** FastAPI with versioned routes and strict request contracts.
3. **Decision domain:** serializable scenario, variable, constraint, objective, and result contracts.
4. **Solver abstraction:** `SolverAdapter` and `SolverRegistry`; initial implementation uses SciPy's HiGHS-backed interface for LP/MILP.
5. **Data foundation:** future repositories for master data, units, BOM, demand, resources, and scenario snapshots.
6. **Governance:** future immutable decision events, approval state machine, and controlled execution boundary.
7. **Infrastructure:** containerized API and PostgreSQL service. Database migrations and persistence are not yet wired into the API.

## Design rules

- Validate model references and bounds before invoking a solver.
- Keep solver-specific types behind adapters.
- Keep model inputs and outputs serializable and versionable.
- A solver result is never an execution command.
- Human approval and authorization must precede external write-back.
- Reproducibility requires the same model, data, solver version, options, and execution environment; it does not eliminate uncertainty in operations.

## Current solver contract

Implemented: linear objective, linear constraints, continuous/integer/binary variables, bounds, maximize/minimize, and solve time limit.

Not implemented: QP, MINLP, CP-SAT scheduling, Pareto optimization, stochastic/robust optimization, IIS extraction, distributed solving, warm starts, or heuristic fallback.
