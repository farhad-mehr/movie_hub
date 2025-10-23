from sqlalchemy.orm import Session
from crud.permission.permission_read_crud import PermissionRead
from crud.permission.permission_write_crud import PermissionWrite
from db.enums.roles_and_permissions import PermissionsEnum
from typing import List
from models.pbac.permission_model import PermissionModel
from sqlalchemy.exc import SQLAlchemyError


class PermissionCreateService:
    def __init__(self, db_s: Session) -> None:
        self.db_s = db_s
        self.permission_read = PermissionRead(db_s)
        self.permission_write = PermissionWrite(db_s)

    def create(self, permissions: List[PermissionsEnum], commit_it: bool = True):
        permission_list: List[PermissionModel] = []
        try:
            for p in permissions:
                permission = self.permission_read.get_one(
                    self.permission_read.SearchBy.PermissionNAME, value=p.value
                )
                if permission:
                    continue

                permission_list.append(
                    self.permission_write.create({"name": p}, commit=commit_it)
                )
            return permission_list
        except SQLAlchemyError as e:
            self.db_s.rollback()
            raise e
        except Exception as e:
            self.db_s.rollback()
            raise e
