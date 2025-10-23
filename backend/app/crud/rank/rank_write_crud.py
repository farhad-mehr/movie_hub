from models.movie.ranking_model import RankingModel
from crud.base.base_write_crud import BaseWrite
from sqlalchemy.orm import Session


class RankWrite(BaseWrite[RankingModel]):
    def __init__(self, db_s: Session):
        super().__init__(RankingModel, db_s)
