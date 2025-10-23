from db.base import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import UUID, Enum, ForeignKey, UniqueConstraint
import uuid
from db.enums.rankings_names import RankingsNamesEnum


class RankingModel(Base):
    __tablename__ = "ranks"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),  # save uuid itself not string
        primary_key=True,
        default=uuid.uuid4,
        nullable=False,
        unique=True,
        index=True,
    )
    rank_name: Mapped[RankingsNamesEnum] = mapped_column(
        Enum(RankingsNamesEnum), nullable=False, default=RankingsNamesEnum.NOTRanked
    )
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID, ForeignKey("users.id"), nullable=False
    )
    movie_id: Mapped[uuid.UUID] = mapped_column(
        UUID, ForeignKey("movies.id"), nullable=False
    )

    __table_args__ = (
        UniqueConstraint("user_id", "movie_id", name="unique_user_movie_rank"),
    )
