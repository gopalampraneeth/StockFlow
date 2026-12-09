from sqlalchemy import Column,Integer,Float,DateTime,ForeignKey,func
from app.database.database import Base

class Sales(Base):

    __tablename__='sales'

    id=Column(Integer,primary_key=True,nullable=False)
    product_id=Column(Integer,ForeignKey('products.id'),nullable=False)
    quantity=Column(Integer,nullable=False)
    unit_price=Column(Float,nullable=False)
    total_price=Column(Float,nullable=True)
    created_at=Column(DateTime,server_default=func.now())