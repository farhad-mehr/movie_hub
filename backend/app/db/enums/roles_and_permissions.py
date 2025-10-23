from enum import Enum
from typing import Dict, List


class RoleEnum(str, Enum):
    ROOT = "root"
    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"


class PermissionsEnum(str, Enum):
    READPOST = "read_posts"
    DELTEPOST = "delete_post"
    CREATEPOST = "create_user"
    DELETEUSER = "delete_user"
    MODIFYUSER = "modify_user"
    MODIFYPOST = "modify_posts"
    MODIFYADMIN = "modify_admin"
    DELTEADMIN = "delete_admin"
    CREATEADMIN = "create_admin"
    GETUSERS = "get_users"


role_permission_mapper: Dict[RoleEnum, List[PermissionsEnum]] = {
    RoleEnum.ROOT: [
        PermissionsEnum.READPOST,
        PermissionsEnum.DELTEPOST,
        PermissionsEnum.CREATEPOST,
        PermissionsEnum.DELETEUSER,
        PermissionsEnum.MODIFYUSER,
        PermissionsEnum.MODIFYPOST,
        PermissionsEnum.MODIFYADMIN,
        PermissionsEnum.DELTEADMIN,
        PermissionsEnum.CREATEADMIN,
        PermissionsEnum.GETUSERS,
    ],
    RoleEnum.ADMIN: [
        PermissionsEnum.READPOST,
        PermissionsEnum.DELTEPOST,
        PermissionsEnum.CREATEPOST,
        PermissionsEnum.DELETEUSER,
        PermissionsEnum.MODIFYUSER,
        PermissionsEnum.MODIFYPOST,
        PermissionsEnum.GETUSERS,
    ],
    RoleEnum.USER: [
        PermissionsEnum.READPOST,
        PermissionsEnum.DELTEPOST,
        PermissionsEnum.CREATEPOST,
        PermissionsEnum.MODIFYPOST,
    ],
    RoleEnum.GUEST: [
        PermissionsEnum.READPOST,
    ],
}
