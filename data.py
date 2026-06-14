from pydantic import BaseModel
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,String,Integer,Date,DATETIME

Base = declarative_base()

class User(BaseModel):
    id:int
    name:str
    mobile:str
    email:str
    password:str
    dob:str


#sqlalchemy model for orm
class User1(Base):
    __tablename__ ="user1"
    id=Column(Integer,primary_key=True)
    name=Column(String)
    mobile=Column(String)
    email=Column(String)
    password=Column(String)
    dob=Column(String)

class Hobby(Base):
    __tablename__ ="hobbies"
    id=Column(Integer,primary_key=True)
    user_id=Column(Integer)
    description=Column(String)