from pydantic import BaseModel
from pydantic import BaseModel, EmailStr
from typing import Optional , Annotated
from datetime import datetime
from pydantic.types import conint

class Postbase(BaseModel):
    title: str 
    content: str              
    published: bool = True

class postcreate(Postbase):
    pass

class userout(BaseModel) :
    id :int
    email: EmailStr
    created_at :datetime

class Postresponse(Postbase):
    id:int
    title : str
    content :  str
    created_at : datetime
    owner : userout

    class Config :
        orm_mode = True

class response(Postbase):
    id : int
    title : str
    content : str
    created_at : datetime
    owner_id: int
    published: bool
    

class userbase(BaseModel):
    email : EmailStr
    password : str
    id : int

class createuser(BaseModel):
    email :EmailStr
    password : str

    class Config :
        from_attributes = True

        
class auth (BaseModel):
    email : EmailStr
    password : str

class Token (BaseModel):
    access_token : str
    token_type : str

class token_data(BaseModel):
    id : Optional[int] = None

VoteDirection = conint(le=1)

class vote(BaseModel):
    post_id : int
    dir: Annotated[int,conint(le =1)]


