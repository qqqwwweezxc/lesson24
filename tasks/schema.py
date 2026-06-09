from ninja import Schema
from datetime import datetime
from typing import Optional


class TaskSchema(Schema):
    id: int
    title: str
    description: str
    status: str
    created_at: datetime
    due_date: datetime


class TaskCreateSchema(Schema):
    title: str
    description: Optional[str] = None
    due_date: datetime


class TaskUpdateSchema(Schema):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    due_date: Optional[datetime] = None
