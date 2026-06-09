from ninja import Schema
from datetime import date


class GenreSchema(Schema):
    id: int
    name: str


class MovieCreateSchema(Schema):
    title: str
    description: str
    release_date: date
    rating: float


class MovieSchema(Schema):
    id: int
    title: str
    description: str
    release_date: date
    rating: float


class ReviewCreateSchema(Schema):
    author: str
    text: str
    rating: int