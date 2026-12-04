from fastapi import APIRouter, HTTPException
from dios.optimization.registry import solver_registry
from dios.schemas.optimization import OptimizationRequest, OptimizationResponse

router = APIRouter(prefix="/optimization", tags=["optimization"])

@router.post("/solve", response_model=OptimizationResponse)
def solve_optimization(payload: OptimizationRequest) -> OptimizationResponse:
    try:
        return solver_registry.get("scipy-highs").solve(payload)
    except Exception as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
