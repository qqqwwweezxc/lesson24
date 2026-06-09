from ninja import Schema
from typing import Optional, List
from datetime import datetime


class ProductSchema(Schema):
    id: int
    name: str
    description: str
    price: float
    stock: int


class ProductCreateSchema(Schema):
    name: str
    description: str
    price: float
    stock: int


class CartSchema(Schema):
    product_id: int
    quantity: int


class OrderItemSchema(Schema):
    product: str
    quantity: int


class OrderSchema(Schema):
    id: int
    status: str
    created_at: datetime