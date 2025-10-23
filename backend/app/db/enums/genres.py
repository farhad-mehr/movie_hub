from enum import Enum


class GenresEnum(str, Enum):
    COMEDY = "comedy"
    DRAMA = "drama"
    WESTERN = "western"
    FANTASY = "fantasy"
    THRILLER = "thriller"
    SCIFI = "sci_fi"
    ACTION = "action"
    MYSTERY = "mystery"
    CRIME = "crime"
