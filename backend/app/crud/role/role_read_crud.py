from models.pbac.role_model import RoleModel
from crud.base.base_read_crud import BaseRead
from sqlalchemy.orm import Session
from crud.enum.crud_enums import SearchBy_Role


class RoleRead(BaseRead[RoleModel, SearchBy_Role]):
    SearchBy = SearchBy_Role

    def __init__(self, db_s: Session):
        super().__init__(RoleModel, db_s)
