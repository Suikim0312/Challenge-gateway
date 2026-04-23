import uuid
from datetime import datetime
from typing import Optional
from sqlalchemy import String, DateTime, func, Integer, Text, Boolean, Uuid
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base_class import Base
import enum

class CompetitionFormat(str, enum.Enum):
    ONLINE = "online"
    OFFLINE = "offline"
    HYBRID = "hybrid"

class CompetitionStatus(str, enum.Enum):
    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"

class Competition(Base):
    __tablename__ = "competitions"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    title: Mapped[str] = mapped_column(String, index=True)
    slug: Mapped[str] = mapped_column(String, unique=True, index=True)
    description: Mapped[str] = mapped_column(Text)
    short_description: Mapped[Optional[str]] = mapped_column(String(255))
    
    organizer: Mapped[Optional[str]] = mapped_column(String)
    format: Mapped[str] = mapped_column(String, default=CompetitionFormat.ONLINE)
    
    difficulty_level: Mapped[Optional[str]] = mapped_column(String)
    country: Mapped[Optional[str]] = mapped_column(String)
    city: Mapped[Optional[str]] = mapped_column(String)
    
    start_date: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))
    end_date: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))
    registration_deadline: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True))
    
    participation_fee: Mapped[Optional[int]] = mapped_column(Integer, default=0) # in smallest currency unit or 0 for free
    prize_info: Mapped[Optional[str]] = mapped_column(String)
    
    team_allowed: Mapped[bool] = mapped_column(Boolean, default=True)
    min_team_size: Mapped[int] = mapped_column(Integer, default=1)
    max_team_size: Mapped[Optional[int]] = mapped_column(Integer)
    
    source_url: Mapped[Optional[str]] = mapped_column(String)
    official_website: Mapped[Optional[str]] = mapped_column(String)
    image_url: Mapped[Optional[str]] = mapped_column(String)
    
    status: Mapped[str] = mapped_column(String, default=CompetitionStatus.DRAFT)
    
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
