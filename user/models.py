from sqlalchemy import Column,Integer,String,DATETIME
from src.src.utils.db import Base

class UserModel(Base):
    __tablename__="user_table"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    username=Column(String,nullable=False)
    hash_password=Column(String,nullable=False)
    email=Column(String)
    mobile_number=Column(Integer)