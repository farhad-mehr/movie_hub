from enum import Enum
from typing import Dict


class RankingsNamesEnum(str, Enum):
    EXCELLENT = "excellent"
    GOOD = "good"
    OKAY = "okay"
    BAD = "bad"
    TERRIBLE = "terrible"
    NOTRanked = "not_ranked"


class RankingsvaluesEnum(int, Enum):
    EXCELLENT = 1
    GOOD = 2
    OKAY = 3
    BAD = 4
    TERRIBLE = 5
    NOTRanked = 0


rank_and_values: Dict[RankingsNamesEnum, RankingsvaluesEnum] = {
    RankingsNamesEnum.EXCELLENT: RankingsvaluesEnum.EXCELLENT,
    RankingsNamesEnum.OKAY: RankingsvaluesEnum.OKAY,
    RankingsNamesEnum.GOOD: RankingsvaluesEnum.GOOD,
    RankingsNamesEnum.BAD: RankingsvaluesEnum.BAD,
    RankingsNamesEnum.TERRIBLE: RankingsvaluesEnum.TERRIBLE,
    RankingsNamesEnum.NOTRanked: RankingsvaluesEnum.NOTRanked,
}
