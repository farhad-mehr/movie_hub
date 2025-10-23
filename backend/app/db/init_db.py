from db.session import local_session
from sqlalchemy.orm import Session
from db.enums.roles_and_permissions import RoleEnum, PermissionsEnum
from services.pbac.permission_create_service import PermissionCreateService
from contextlib import contextmanager
from services.pbac.role_create_service import RoleCreateService
from services.user.user_get_service import UserGetService
from getpass import getpass
from schemas.user.user_schema import UserCreateSchema
from services.user.user_create_service import UserCreate
from services.pbac.role_get_service import RoleGetService
from crud.enum.crud_enums import SearchBy_Role


@contextmanager
def get_db_session():
    db = local_session()
    try:
        yield db
    finally:
        db.close()


class Seed:
    def __init__(self, db_s: Session) -> None:
        self.db_s = db_s

    def __build_permissions(self):
        PermissionCreateService(self.db_s).create(list(PermissionsEnum), commit_it=True)

    def __build_roles(self):
        for r in list(RoleEnum):
            RoleCreateService(self.db_s).create(role_type=r, commit_it=True)

    def __make_root(self):

        if UserGetService(self.db_s).get_all_by_role(RoleEnum.ROOT):
            return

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

        data = UserCreateSchema(
            first_name="_",
            last_name="_",
            email=email,
            password=password1,
            user_name="root",
        )
        RoleGetService(self.db_s).get_role(searchby=SearchBy_Role.name, v="root")
        # UserCreate(self.db_s).create()

    def init_db(self):
        try:
            self.__make_root()
            self.db_s.commit()
        except Exception as e:
            self.db_s.rollback()
            print(f"Error while seeding data: {e}")
            raise
