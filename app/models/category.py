from app.database.database import Base
from sqlalchemy import Column,Integer,String

class Category(Base):
    __tablename__='categories'

    id=Column(Integer,primary_key=True,nullable=False)
    name=Column(String,nullable=False)
    description=Column(String,nullable=True)

    