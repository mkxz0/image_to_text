# DIOS Core

**Decision Intelligence Operating System** — hybrid modular foundation for operational decision intelligence.

> Release 1 establishes the API and optimization foundation. It includes FastAPI, strict LP/MILP contracts, a solver adapter backed by SciPy/HiGHS, tests, and container configuration. Enterprise connectors, persistent scenarios, approval workflows, and distributed workers are not yet implemented.

## Run locally

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn dios.main:app --app-dir backend --reload
```

API: `/health`, `/ready`, and `/docs`.

## Run with Docker

```bash
docker compose up --build
```

## Example solve request

```json
{
  "name": "sample-production-mix",
  "sense": "maximize",
  "variables": [
    {"name": "chairs", "objective": 25},
    {"name": "tables", "objective": 40}
  ],
  "constraints": [
    {"name": "wood", "coefficients": {"chairs": 3, "tables": 5}, "upper_bound": 300},
    {"name": "labor", "coefficients": {"chairs": 4, "tables": 2}, "upper_bound": 200}
  ]
}
```

See [architecture](docs/architecture.md) and [roadmap](docs/roadmap.md). The current solver supports linear objectives and constraints with continuous, integer, and binary variables. It does not yet support QP/MINLP, CP-SAT, stochastic/robust optimization, IIS, or distributed solving.
