from db.base import Base
from sqlalchemy import UUID, Enum
import uuid
from sqlalchemy.orm import mapped_column, Mapped, relationship
from db.enums.roles_and_permissions import RoleEnum
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from .permission_model import PermissionModel
    from ..user.user_model import UserModel


class RoleModel(Base):
    __tablename__ = "roles"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        unique=True,
        nullable=False,
        default=uuid.uuid4,
    )
    name: Mapped[RoleEnum] = mapped_column(
        Enum(RoleEnum),
        nullable=False,
        unique=True,
    )
    permissions: Mapped[List["PermissionModel"]] = relationship(
        "PermissionModel",
        secondary="role_permissions",
        viewonly=False,
    )
    users: Mapped[List["UserModel"]] = relationship("UserModel", back_populates="role")
