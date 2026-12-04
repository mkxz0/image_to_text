# DIOS Core — Technical Roadmap

## Release 1: Core foundation

### Platform
- [x] FastAPI application and versioned routes
- [x] Health and readiness endpoints
- [x] Environment-based configuration
- [x] Docker image and Compose topology
- [ ] CI, dependency scanning, structured logs, request IDs, and metrics

### Optimization
- [x] Solver-neutral request contract
- [x] HiGHS-backed LP/MILP adapter
- [x] Continuous, integer, and binary variables
- [x] Input validation and time limits
- [ ] IIS/conflict diagnostics and elastic constraints
- [ ] Independently verified benchmark suite and reproducibility manifest

### Decision models
- [ ] Migrate production-mix model from browser prototype
- [ ] Migrate replenishment/inventory model and verify penalty semantics
- [ ] Domain validation, units of measure, and scenario versioning

### Data and governance
- [ ] PostgreSQL schema, migrations, and repositories
- [ ] Scenario persistence and model version records
- [ ] Decision audit events and approval workflow
- [ ] Role-based authorization
- [ ] Recommendation-only execution boundary until approved

### Experience and integration
- [ ] Connect web UI to API
- [ ] API-side Excel import/export
- [ ] ERP-neutral integration contract and connector framework

## Later releases
- OR-Tools CP-SAT scheduling adapter
- QP/MINLP solver adapters selected by problem class
- Robust and stochastic optimization
- Multiobjective Pareto analysis
- Distributed workers, queue, and solver grid
- Demand forecasting as a separate service
- ERP/MES/WMS/TMS connectors and controlled write-back
- SSO, tenant isolation, encryption/key management, backup and disaster recovery
- On-premise/Kubernetes deployment profiles
- Security and compliance readiness program

## Definition of done

A capability is not complete until it has a versioned contract, validation, automated tests, benchmark/acceptance cases, operational failure behavior, and documentation of assumptions and limits.
