import uuid
from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.competition import Competition
from app.schemas.competition import CompetitionCreate, CompetitionUpdate

class CompetitionService:
    async def get_by_id(self, db: AsyncSession, id: uuid.UUID) -> Optional[Competition]:
        result = await db.execute(select(Competition).where(Competition.id == id))
        return result.scalar_one_or_none()

    async def get_by_slug(self, db: AsyncSession, slug: str) -> Optional[Competition]:
        result = await db.execute(select(Competition).where(Competition.slug == slug))
        return result.scalar_one_or_none()

    async def get_multi(self, db: AsyncSession, skip: int = 0, limit: int = 100) -> List[Competition]:
        result = await db.execute(select(Competition).offset(skip).limit(limit))
        return list(result.scalars().all())

    async def create(self, db: AsyncSession, obj_in: CompetitionCreate) -> Competition:
        obj_in_data = obj_in.model_dump()
        db_obj = Competition(**obj_in_data)
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def update(self, db: AsyncSession, db_obj: Competition, obj_in: CompetitionUpdate) -> Competition:
        obj_data = db_obj.__dict__
        update_data = obj_in.model_dump(exclude_unset=True)
        for field in obj_data:
            if field in update_data:
                setattr(db_obj, field, update_data[field])
        db.add(db_obj)
        await db.commit()
        await db.refresh(db_obj)
        return db_obj

    async def remove(self, db: AsyncSession, id: uuid.UUID) -> Optional[Competition]:
        result = await db.execute(select(Competition).where(Competition.id == id))
        obj = result.scalar_one_or_none()
        if obj:
            await db.delete(obj)
            await db.commit()
        return obj

competition_service = CompetitionService()
