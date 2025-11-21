from fastapi import FastAPI
from .core.config import settings
from .api.router import router as api_router

def create_app() -> FastAPI:
    app = FastAPI(title=settings.PROJECT_NAME)

    # incluir rotas
    app.include_router(api_router, prefix=settings.API_V1_PREFIX)

    return app

app = create_app()
