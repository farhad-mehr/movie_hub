from db.base import Base
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import UUID, String
import uuid
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from .genre_model import GenreModel
    from .review_model import ReviewModel


class MovieModel(Base):
    __tablename__ = "movies"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),  # save uuid itself not string
        primary_key=True,
        default=uuid.uuid4,
        nullable=False,
        unique=True,
        index=True,
    )
    title: Mapped[str] = mapped_column(String, nullable=False)
    poster_path: Mapped[str] = mapped_column(String, nullable=False, default="")
    youtube_id: Mapped[str] = mapped_column(String, nullable=True)
    review: Mapped[List["ReviewModel"]] = mapped_column(String, nullable=True)
    genres: Mapped[List["GenreModel"]] = relationship(
        "GenreModel", secondary="movie_genres", back_populates="movies"
    )
