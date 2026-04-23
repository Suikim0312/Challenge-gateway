from fastapi import APIRouter
from app.api.v1.endpoints import health, auth, competitions, favorites

api_router = APIRouter()

api_router.include_router(health.router, tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(competitions.router, prefix="/competitions", tags=["competitions"])
api_router.include_router(favorites.router, prefix="/favorites", tags=["favorites"])
