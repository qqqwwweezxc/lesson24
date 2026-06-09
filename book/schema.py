from ninja import Schema


class BookCreateSchema(Schema):
    title: str
    author: str
    description: str


class BookSchema(Schema):
    id: int
    title: str
    author: str
    description: str
    available: bool


class GenreCreateSchema(Schema):
    name: str