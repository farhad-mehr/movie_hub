from models.movie.genre_model import GenreModel
from crud.base.base_write_crud import BaseWrite
from sqlalchemy.orm import Session


class GenreWrite(BaseWrite[GenreModel]):
    def __init__(self, db_s: Session):
        super().__init__(GenreModel, db_s)
