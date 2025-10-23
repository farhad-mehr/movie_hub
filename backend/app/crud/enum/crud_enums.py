from enum import Enum


class SearchBy_User(str, Enum):
    EMAIL = "email"
    ID = "id"
    USERNAME = "user_name"
    ROLE = "role"


class SearchBy_Rank(str, Enum):
    ID = "id"
    RANKNAME = "rank_name"


class SearchBy_Role(str, Enum):
    ID = "id"
    ROLENAME = "name"


class SearchBy_Permission(str, Enum):
    ID = "id"
    PermissionNAME = "name"


class SearchBy_Movie(str, Enum):
    ID = "id"
    MOVIENAME = "title"


class SearchBy_Genre(str, Enum):
    ID = "id"
    GENRENAME = "genre_name"
