from db.session import localsession
from contextlib import contextmanager
from core.roles_and_permissions import PermissionsEnum, RoleEnum, role_permission_mapper
from crud.permission_crud.create_permission import PermissionCreate
from models.authmodels.Permission import PermissionModel
from typing import List
from models.authmodels.Role import RoleModel
from crud.user_crud.create_user import UserCreate
from models.usermodels.user import UserModel
from getpass import getpass
from sqlalchemy.orm import Session
from crud.role_crud.create_role import RoleCreate
from schemas.user.user_schema import UserBuildSchema
from crud.permission_crud.get_permission import PermissionGet, SearchBy as searchbyp
from crud.role_crud.get_role import RoleGet, SearchBy as searchbyr
from utils.hashing import Hash


@contextmanager
def get_db_session():
    db = localsession()
    try:
        yield db
    finally:
        db.close()


class Seed:
    def __init__(self, db_s: Session) -> None:
        self.db_s = db_s

    def __build_permissions(self) -> List[PermissionModel]:
        p_list: List[PermissionModel] = []
        for p in PermissionsEnum:
            existing = PermissionGet(self.db_s).get_one(
                search_by=searchbyp.NAME, value=p
            )
            if existing:
                p_list.append(existing)
                continue

            p_list.append(
                PermissionCreate(self.db_s).create_permission(
                    permission_type=p, commit=False
                )
            )
        return p_list

    def __build_roles(self):
        ps_in_db = self.__build_permissions()
        roles_list: List[RoleModel] = []
        ps_for_current_role: List[PermissionModel]

        for r in role_permission_mapper:
            ps_for_current_role = []
            for p in ps_in_db:
                if p.name in role_permission_mapper[r]:
                    ps_for_current_role.append(p)
            existing = RoleGet(db_session=self.db_s).get_one(
                search_by=searchbyr.NAME, value=r
            )
            if existing:
                roles_list.append(existing)
                continue
            roles_list.append(
                RoleCreate(db_session=self.db_s).create_role(
                    role_type=r, permissions_list=ps_for_current_role, commit=False
                )
            )
        return roles_list

    def __make_root(self):

        if self.db_s.query(UserModel).first():
            print("Data already exist.")
            return

        roles_in_db = self.__build_roles()
        root_role: RoleModel | None = None
        for r in roles_in_db:
            if r.name.value == RoleEnum.ROOT.value:
                root_role = r

        email: str = input("enter a valid email.").strip()
        password1: str
        password2: str
        while True:
            password1: str = getpass("enter a valid password.").strip()
            password2: str = getpass("repeat the password.").strip()
            if password1 == password2:
                break
            print("passwords do not match, try again or send q for quit.")
            if input().strip().lower() == "q":
                print("proccess Ended.")
                return

        data = UserBuildSchema(
            fname="_",
            lname="_",
            email=email,
            password=Hash.hash(password1),
            user_name="root",
        )

        if not root_role:
            self.db_s.rollback()
            raise Exception("Failed to create role for ROOT user")
        self.db_s.flush()

        UserCreate(db_session=self.db_s).create_user(
            user_data=data, role=root_role, commit=False
        )
        print(f"your credentials are:\nuser_name:{data.user_name} \nemail:{data.email}")

    def init_db(self):
        try:
            self.__make_root()
            self.db_s.commit()
        except Exception as e:
            self.db_s.rollback()
            print(f"Error while seeding data: {e}")
            raise
