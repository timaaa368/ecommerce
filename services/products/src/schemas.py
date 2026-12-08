from pydantic import BaseModel, Field
import uuid
from datetime import datetime
from decimal import Decimal
from typing import Optional


class CategoryModel(BaseModel):
    uid: uuid.UUID
    name: str
    description: Optional[str] = None


class CategoryCreateModel(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)


class ProductModel(BaseModel):
    uid: uuid.UUID
    name: str
    description: str
    price: Decimal
    image_url: Optional[str] = None
    category_uid: Optional[uuid.UUID] = None
    category: Optional[CategoryModel] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ProductCreateModel(BaseModel):
    name: str
    description: str
    price: Decimal
    available_quantity: int
    category_uid: Optional[uuid.UUID] = None


class ProductUpdateModel(BaseModel):
    name: str
    description: str
    price: Decimal
    category_uid: Optional[uuid.UUID] = None

class CategoryModel(BaseModel):
    uid: uuid.UUID
    name: str
    description: Optional[str] = None

    class Config:
        from_attributes = True