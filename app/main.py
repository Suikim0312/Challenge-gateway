from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from prometheus_fastapi_instrumentator import Instrumentator

from app.core.config import settings
from app.api.v1.api import api_router

def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.PROJECT_NAME,
        openapi_url=f"{settings.API_V1_STR}/openapi.json",
        description="Aggregator of hackathons, olympiads, and tech competitions",
        version="0.1.0",
    )

    # Initialize Prometheus Instrumentator
    Instrumentator().instrument(app).expose(app, endpoint="/metrics")

    # Set all CORS enabled origins
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Allows all origins in dev. Configure specifically for prod.
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(api_router, prefix=settings.API_V1_STR)

    from fastapi.staticfiles import StaticFiles
    from fastapi.responses import FileResponse
    import os
    
    if os.path.exists("static"):
        app.mount("/static", StaticFiles(directory="static"), name="static")

        @app.get("/")
        async def root():
            return FileResponse("static/index.html")

    return app

app = create_app()
