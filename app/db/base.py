# Import all models here to allow Alembic to discover them
from app.db.base_class import Base  # noqa
from app.models.user import User  # noqa
from app.models.competition import Competition  # noqa
from app.models.category import Category  # noqa
from app.models.tag import Tag  # noqa
from app.models.favorite import Favorite  # noqa
