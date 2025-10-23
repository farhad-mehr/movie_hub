from models.pbac.role_model import RoleModel
from crud.base.base_write_crud import BaseWrite
from sqlalchemy.orm import Session


class RoleWrite(BaseWrite[RoleModel]):
    def __init__(self, db_s: Session):
        super().__init__(RoleModel, db_s)
