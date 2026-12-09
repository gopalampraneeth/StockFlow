from app.database.database import Base
from sqlalchemy import Column,Integer,String

class Supplier(Base):

    __tablename__='supplier'

    id=Column(Integer,primary_key=True,nullable=False)
    name=Column(String,nullable=False)
    email=Column(String,nullable=True)
    phone=Column(String,nullable=True)
    address=Column(String,nullable=True)
    