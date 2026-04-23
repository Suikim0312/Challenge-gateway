import uuid
from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select

from app.api.dependencies import SessionDep, ActiveUser
from app.models.favorite import Favorite
from app.models.competition import Competition
from app.schemas.competition import CompetitionResponse

router = APIRouter()

@router.get("/", response_model=List[CompetitionResponse])
async def get_favorites(
    db: SessionDep,
    current_user: ActiveUser,
) -> Any:
    query = (
        select(Competition)
        .join(Favorite, Favorite.competition_id == Competition.id)
        .where(Favorite.user_id == current_user.id)
    )
    result = await db.execute(query)
    return list(result.scalars().all())

@router.post("/{competition_id}")
async def add_favorite(
    competition_id: uuid.UUID,
    db: SessionDep,
    current_user: ActiveUser,
) -> Any:
    comp_result = await db.execute(select(Competition).where(Competition.id == competition_id))
    if not comp_result.scalar_one_or_none():
        raise HTTPException(status_code=404, detail="Competition not found")
        
    fav_result = await db.execute(
        select(Favorite).where(
            Favorite.user_id == current_user.id,
            Favorite.competition_id == competition_id
        )
    )
    if fav_result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Already in favorites")
        
    favorite = Favorite(user_id=current_user.id, competition_id=competition_id)
    db.add(favorite)
    await db.commit()
    return {"ok": True}

@router.delete("/{competition_id}")
async def remove_favorite(
    competition_id: uuid.UUID,
    db: SessionDep,
    current_user: ActiveUser,
) -> Any:
    fav_result = await db.execute(
        select(Favorite).where(
            Favorite.user_id == current_user.id,
            Favorite.competition_id == competition_id
        )
    )
    fav = fav_result.scalar_one_or_none()
    if not fav:
        raise HTTPException(status_code=404, detail="Favorite not found")
        
    await db.delete(fav)
    await db.commit()
    return {"ok": True}
