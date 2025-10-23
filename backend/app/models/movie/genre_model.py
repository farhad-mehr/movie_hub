from db.base import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import UUID, Enum
import uuid
from db.enums.genres import GenresEnum


class GenreModel(Base):
    __tablename__ = "genres"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),  # save uuid itself not string
        primary_key=True,
        default=uuid.uuid4,
        nullable=False,
        unique=True,
        index=True,
    )
    genre_name: Mapped[GenresEnum] = mapped_column(Enum(GenresEnum), nullable=False)
