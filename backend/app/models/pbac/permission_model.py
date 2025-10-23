from db.base import Base
from sqlalchemy import UUID, Enum
import uuid
from sqlalchemy.orm import mapped_column, Mapped
from db.enums.roles_and_permissions import PermissionsEnum


class PermissionModel(Base):
    __tablename__ = "permissions"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        unique=True,
        nullable=False,
        default=uuid.uuid4,
    )
    name: Mapped[PermissionsEnum] = mapped_column(
        Enum(PermissionsEnum),
        nullable=False,
        unique=True,
    )
