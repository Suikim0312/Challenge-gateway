import uuid
from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class CompetitionBase(BaseModel):
    title: str
    slug: str
    description: str
    short_description: Optional[str] = None
    organizer: Optional[str] = None
    format: str = "online"
    difficulty_level: Optional[str] = None
    country: Optional[str] = None
    city: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    registration_deadline: Optional[datetime] = None
    participation_fee: Optional[int] = 0
    prize_info: Optional[str] = None
    team_allowed: bool = True
    min_team_size: int = 1
    max_team_size: Optional[int] = None
    source_url: Optional[str] = None
    official_website: Optional[str] = None
    image_url: Optional[str] = None
    status: str = "draft"

class CompetitionCreate(CompetitionBase):
    pass

class CompetitionUpdate(CompetitionBase):
    title: Optional[str] = None
    slug: Optional[str] = None
    description: Optional[str] = None

class CompetitionResponse(CompetitionBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
