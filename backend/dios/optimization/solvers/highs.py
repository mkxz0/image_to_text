from time import perf_counter
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix
from dios.optimization.solvers.base import SolverAdapter
from dios.schemas.optimization import OptimizationRequest, OptimizationResponse

class HighsSolver(SolverAdapter):
    """LP/MILP adapter using SciPy's HiGHS-backed milp interface."""
    name = "scipy-highs"

    def solve(self, request: OptimizationRequest) -> OptimizationResponse:
        started = perf_counter()
        variables = request.variables
        count = len(variables)
        index = {v.name: i for i, v in enumerate(variables)}
        objective = np.array([v.objective for v in variables], dtype=float)
        if request.sense == "maximize":
            objective = -objective

        lower = np.array([
            0.0 if v.kind == "binary" and v.lower_bound is None
            else -np.inf if v.lower_bound is None else v.lower_bound
            for v in variables
        ], dtype=float)
        upper = np.array([
            1.0 if v.kind == "binary" and v.upper_bound is None
            else np.inf if v.upper_bound is None else v.upper_bound
            for v in variables
        ], dtype=float)
        integrality = np.array([0 if v.kind == "continuous" else 1 for v in variables], dtype=int)

        linear_constraints = None
        if request.constraints:
            matrix = lil_matrix((len(request.constraints), count), dtype=float)
            row_lower = np.full(len(request.constraints), -np.inf)
            row_upper = np.full(len(request.constraints), np.inf)
            for row, constraint in enumerate(request.constraints):
                for name, coefficient in constraint.coefficients.items():
                    matrix[row, index[name]] = coefficient
                if constraint.lower_bound is not None:
                    row_lower[row] = constraint.lower_bound
                if constraint.upper_bound is not None:
                    row_upper[row] = constraint.upper_bound
            linear_constraints = LinearConstraint(matrix.tocsr(), row_lower, row_upper)

        result = milp(
            c=objective,
            integrality=integrality,
            bounds=Bounds(lower, upper),
            constraints=linear_constraints,
            options={"time_limit": request.time_limit_seconds},
        )
        status_map = {0: "optimal", 1: "limit_reached", 2: "infeasible", 3: "unbounded", 4: "solver_error"}
        status = status_map.get(int(result.status), "unknown")
        solution = {}
        objective_value = None
        if result.x is not None:
            solution = {v.name: float(result.x[i]) for i, v in enumerate(variables)}
            if result.fun is not None:
                objective_value = float(-result.fun if request.sense == "maximize" else result.fun)
        return OptimizationResponse(
            scenario_name=request.name,
            status=status,
            solver=self.name,
            objective_value=objective_value,
            variables=solution,
            message=str(result.message),
            solve_time_ms=(perf_counter() - started) * 1000,
        )
