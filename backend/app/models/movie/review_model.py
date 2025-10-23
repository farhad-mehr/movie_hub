from db.base import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import UUID, ForeignKey, String, DateTime, func
import uuid


class ReviewModel(Base):
    __tablename__ = "reviews"
    id = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    movie_id = mapped_column(
        UUID(as_uuid=True), ForeignKey("movies.id"), nullable=False
    )
    text: Mapped[str] = mapped_column(String, nullable=False)
    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("users.id"), nullable=False
    )
    created_at = mapped_column(DateTime(timezone=True), server_default=func.now())
