from models.movie.genre_model import GenreModel
from crud.base.base_read_crud import BaseRead
from sqlalchemy.orm import Session
from crud.enum.crud_enums import SearchBy_Genre


class GenreRead(BaseRead[GenreModel, SearchBy_Genre]):
    SearchBy = SearchBy_Genre

    def __init__(self, db_s: Session):
        super().__init__(GenreModel, db_s)
