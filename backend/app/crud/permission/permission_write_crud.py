from models.pbac.permission_model import PermissionModel
from crud.base.base_write_crud import BaseWrite
from sqlalchemy.orm import Session


class PermissionWrite(BaseWrite[PermissionModel]):
    def __init__(self, db_s: Session):
        super().__init__(PermissionModel, db_s)
