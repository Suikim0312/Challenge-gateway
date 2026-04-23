from fastapi import APIRouter

router = APIRouter()

@router.get("/health", response_model=dict)
async def health_check():
    """
    Check if the application is running.
    """
    return {
        "status": "ok",
        "message": "Challenge Gateway API is running"
    }
