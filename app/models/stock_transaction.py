from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,func
from app.database.database import Base


class StockTransaction(Base):

    __tablename__='stock_transaction'

    id=Column(Integer,nullable=False,primary_key=True)
    product_id=Column(Integer,ForeignKey('products.id'),nullable=False)
    transaction_type=Column(String,nullable=False)
    quantity=Column(Integer,nullable=False)
    created_at=Column(DateTime,server_default=func.now())