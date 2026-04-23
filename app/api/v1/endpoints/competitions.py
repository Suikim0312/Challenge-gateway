import uuid
from typing import Any, List
from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import SessionDep, ActiveUser, AdminUser
from app.schemas.competition import CompetitionResponse, CompetitionCreate, CompetitionUpdate
from app.services.competition import competition_service

router = APIRouter()

@router.get("/", response_model=List[CompetitionResponse])
async def read_competitions(
    db: SessionDep,
    skip: int = 0,
    limit: int = 100,
    search: str | None = None,
    difficulty_level: str | None = None,
) -> Any:
    from sqlalchemy import select
    from app.models.competition import Competition
    query = select(Competition)
    if search:
        query = query.where(Competition.title.icontains(search) | Competition.description.icontains(search))
    if difficulty_level:
        query = query.where(Competition.difficulty_level == difficulty_level)
    
    query = query.offset(skip).limit(limit)
    result = await db.execute(query)
    return list(result.scalars().all())

@router.get("/{id}", response_model=CompetitionResponse)
async def read_competition(
    id: uuid.UUID,
    db: SessionDep,
) -> Any:
    comp = await competition_service.get_by_id(db, id=id)
    if not comp:
        raise HTTPException(status_code=404, detail="Competition not found")
    return comp

@router.post("/", response_model=CompetitionResponse)
async def create_competition(
    *,
    db: SessionDep,
    comp_in: CompetitionCreate,
    current_user: AdminUser,
) -> Any:
    comp = await competition_service.get_by_slug(db, slug=comp_in.slug)
    if comp:
        raise HTTPException(status_code=400, detail="Competition with this slug already exists.")
    comp = await competition_service.create(db, obj_in=comp_in)
    return comp

@router.put("/{id}", response_model=CompetitionResponse)
async def update_competition(
    *,
    db: SessionDep,
    id: uuid.UUID,
    comp_in: CompetitionUpdate,
    current_user: AdminUser,
) -> Any:
    comp = await competition_service.get_by_id(db, id=id)
    if not comp:
        raise HTTPException(status_code=404, detail="Competition not found")
    comp = await competition_service.update(db, db_obj=comp, obj_in=comp_in)
    return comp

@router.delete("/{id}")
async def delete_competition(
    *,
    db: SessionDep,
    id: uuid.UUID,
    current_user: AdminUser,
) -> Any:
    comp = await competition_service.remove(db, id=id)
    if not comp:
        raise HTTPException(status_code=404, detail="Competition not found")
    return {"ok": True}
