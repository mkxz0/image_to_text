from dios.optimization.solvers.base import SolverAdapter
from dios.optimization.solvers.highs import HighsSolver

class SolverRegistry:
    """Registry for solver adapters; new engines can be added without API changes."""
    def __init__(self) -> None:
        self._solvers: dict[str, SolverAdapter] = {}

    def register(self, solver: SolverAdapter) -> None:
        self._solvers[solver.name] = solver

    def get(self, name: str) -> SolverAdapter:
        try:
            return self._solvers[name]
        except KeyError as exc:
            raise ValueError(f"solver '{name}' is not registered") from exc

solver_registry = SolverRegistry()
solver_registry.register(HighsSolver())
