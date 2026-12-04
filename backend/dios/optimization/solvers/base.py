from abc import ABC, abstractmethod
from dios.schemas.optimization import OptimizationRequest, OptimizationResponse

class SolverAdapter(ABC):
    name: str

    @abstractmethod
    def solve(self, request: OptimizationRequest) -> OptimizationResponse:
        """Solve a validated optimization request."""
