from sqlalchemy import Integer,Float,String,Column
from sqlalchemy.ext.declarative import declarative_base

Base=declarative_base()

class Notes(Base):

    __tablename__= "notes"

    id=Column(Integer, primary_key=True, index=True)
    name=Column(String)
    content=Column(String)