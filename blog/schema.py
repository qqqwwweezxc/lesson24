from ninja import Schema
from datetime import datetime


class PostCreateSchema(Schema):
    title: str
    content: str


class PostSchema(Schema):
    id: int
    title: str
    content: str
    created_at: datetime


class CommentCreateSchema(Schema):
    author: str
    text: str


class TagCreateSchema(Schema):
    name: str