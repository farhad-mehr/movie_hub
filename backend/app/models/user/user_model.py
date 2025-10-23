from db.base import Base
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import UUID, String, ForeignKey, DateTime, func
import uuid
from typing import TYPE_CHECKING
from datetime import datetime

if TYPE_CHECKING:
    from ..pbac.role_model import RoleModel
    from ..pbac.permission_model import PermissionModel


# if column like id uses primarykey=True or unique=True or index=True
# column be indexed so one is enough but if u want id be unique u must insert in
# seperatly
class UserModel(Base):
    __tablename__ = "users"
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),  # save uuid itself not string
        primary_key=True,
        default=uuid.uuid4,
        nullable=False,
        unique=True,
        index=True,
        comment="user uuid",
    )
    first_name: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )
    last_name: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )
    user_name: Mapped[str] = mapped_column(
        String,
        nullable=False,
        unique=True,
        index=True,
    )
    email: Mapped[str] = mapped_column(
        String,
        nullable=False,
        unique=True,
        index=True,
    )
    password: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )
    role_id: Mapped[uuid.UUID] = mapped_column(UUID, ForeignKey("roles.id"))
    role: Mapped["RoleModel"] = relationship("RoleModel", back_populates="users")
    permissions: Mapped["PermissionModel"] = relationship(
        "PermissionModel",
        secondary="user_permissions",
        viewonly=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
    token: Mapped[str] = mapped_column(
        String,
        nullable=False,
    )

    # token
    # referesh_token
    # favourite_genres
