from ninja import Schema
from datetime import datetime


class ServerCreateSchema(Schema):
    name: str
    ip_address: str


class ServerSchema(Schema):
    id: int
    name: str
    ip_address: str
    status: str


class MetricCreateSchema(Schema):
    cpu_usage: float
    memory_usage: float
    load_average: float


class MetricSchema(Schema):
    id: int
    cpu_usage: float
    memory_usage: float
    load_average: float
    created_at: datetime