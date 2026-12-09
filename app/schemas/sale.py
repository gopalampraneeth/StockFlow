from pydantic import BaseModel,ConfigDict,Field
from datetime import datetime

class SaleCreate(BaseModel):

    product_id:int
    quantity: int = Field(gt=0)

class SaleResponse(BaseModel):
    id:int
    product_id:int
    quantity:int
    unit_price:float
    total_price:float
    created_at:datetime
    model_config=ConfigDict(from_attributes=True)

class SaleSummary(BaseModel):
    total_sales: int
    total_quantity: int
    total_revenue: float

    