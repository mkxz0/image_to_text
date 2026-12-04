from fastapi import FastAPI
from dios.api.routes.optimization import router as optimization_router
from dios.core.config import get_settings

settings = get_settings()
app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Modular operational decision intelligence core.",
)
app.include_router(optimization_router, prefix=settings.api_v1_prefix)

@app.get("/health", tags=["platform"])
def health():
    return {"status": "ok", "service": "dios-core"}

@app.get("/ready", tags=["platform"])
def ready():
    return {
        "status": "ready",
        "environment": settings.environment,
        "solver": "scipy-highs",
        "persistence": "not-configured",
    }
