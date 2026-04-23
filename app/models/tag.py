import uuid
from sqlalchemy import String, ForeignKey, Table, Column, Uuid
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base_class import Base

competition_tag = Table(
    "competition_tag",
    Base.metadata,
    Column("competition_id", Uuid, ForeignKey("competitions.id", ondelete="CASCADE"), primary_key=True),
    Column("tag_id", Uuid, ForeignKey("tags.id", ondelete="CASCADE"), primary_key=True),
)

class Tag(Base):
    __tablename__ = "tags"

    id: Mapped[uuid.UUID] = mapped_column(Uuid, primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String, unique=True, index=True)
    slug: Mapped[str] = mapped_column(String, unique=True, index=True)
