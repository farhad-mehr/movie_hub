from models.pbac.permission_model import PermissionModel
from crud.base.base_read_crud import BaseRead
from sqlalchemy.orm import Session
from crud.enum.crud_enums import SearchBy_Permission


class PermissionRead(BaseRead[PermissionModel, SearchBy_Permission]):
    SearchBy = SearchBy_Permission

    def __init__(self, db_s: Session):
        super().__init__(PermissionModel, db_s)
