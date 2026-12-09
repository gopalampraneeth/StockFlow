from pydantic import BaseModel,ConfigDict,Field
from datetime import datetime

class StockTransactionCreate(BaseModel):

    product_id:int
    quantity: int= Field(gt=0)

class StockTransactionResponse(BaseModel):
     
     id:int
     product_id:int
     transaction_type: str
     quantity: int
     created_at: datetime

     model_config=ConfigDict(from_attributes=True)
