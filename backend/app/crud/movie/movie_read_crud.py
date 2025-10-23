from models.movie.movie_model import MovieModel
from crud.base.base_read_crud import BaseRead
from sqlalchemy.orm import Session
from crud.enum.crud_enums import SearchBy_Movie


class MovieRead(BaseRead[MovieModel, SearchBy_Movie]):
    SearchBy = SearchBy_Movie

    def __init__(self, db_s: Session):
        super().__init__(MovieModel, db_s)
