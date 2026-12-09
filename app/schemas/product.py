from pydantic import BaseModel,ConfigDict
from typing import Optional


class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    quantity: int = 0
class ProductResponse(BaseModel):
    id:int
    name: str
    description: Optional[str] = None
    price: float
    quantity: int = 0
    model_config = ConfigDict(from_attributes=True)