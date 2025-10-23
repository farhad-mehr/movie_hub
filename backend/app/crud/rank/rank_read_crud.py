from models.movie.ranking_model import RankingModel
from crud.base.base_read_crud import BaseRead
from sqlalchemy.orm import Session
from crud.enum.crud_enums import SearchBy_Rank


class RankRead(BaseRead[RankingModel, SearchBy_Rank]):
    SearchBy = SearchBy_Rank

    def __init__(self, db_s: Session):
        super().__init__(RankingModel, db_s)
