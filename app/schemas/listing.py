from pydantic import BaseModel, Field
from typing import Literal
from datetime import datetime

CategoryType = Literal["vehicles", "properties", "jobs"]
StatusType = Literal["active", "inactive", "sold", "closed"]

class ListingCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=120)
    description: str = Field(..., min_length=10, max_length=5000)
    category: CategoryType
    location: str = Field(..., min_length=2, max_length=120)
    price: float | None = None
    currency: str = Field(default="USD", min_length=3, max_length=3)
    seller_name: str = Field(..., min_length=2, max_length=80)

class ListingResponse(BaseModel):
    id: str
    title: str
    description: str
    category: CategoryType
    location: str
    price: float | None = None
    currency: str
    seller_name: str
    status: StatusType
    created_at: datetime
