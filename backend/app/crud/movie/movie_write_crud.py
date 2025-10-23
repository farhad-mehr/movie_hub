from models.movie.movie_model import MovieModel
from crud.base.base_write_crud import BaseWrite
from sqlalchemy.orm import Session


class MovieWrite(BaseWrite[MovieModel]):
    def __init__(self, db_s: Session):
        super().__init__(MovieModel, db_s)
