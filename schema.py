from pydantic import BaseModel

class Notescreate(BaseModel):
    name:str
    content:str
