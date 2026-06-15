from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.countries.handler import router as countries_router
from app.api.departments.handler import router as departments_router
from app.api.employees.handler import router as employees_router
from app.core.config import get_settings


def create_app() -> FastAPI:
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.backend_cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/", tags=["system"])
    async def root() -> dict[str, str]:
        return {"service": settings.app_name, "status": "ok"}

    @app.get("/health", tags=["system"])
    async def health() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(employees_router, prefix="/api/employees", tags=["employees"])
    app.include_router(departments_router, prefix="/api/departments", tags=["departments"])
    app.include_router(countries_router, prefix="/api/countries", tags=["countries"])

    return app


app = create_app()
