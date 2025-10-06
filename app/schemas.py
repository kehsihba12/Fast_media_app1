from pydantic import BaseModel,EmailStr,Field
from datetime import datetime
from typing import Optional



class PostBase(BaseModel):
    title : str
    content : str
    is_posted : bool = True
    class Config:
        orm_mode = True


class UserResponse(BaseModel):
    email : EmailStr
    id    : int
    created_at : datetime
    class Config:
        from_attributes = True

class Post(PostBase):
    pass

class PostResponse(PostBase):
    created_at : datetime
    user_id : int
    owner : UserResponse
    class Config:
        from_attributes = True

class PostResponse1(PostBase):
    created_at : datetime
    user_id : int
    owner : UserResponse
    votes : int

    class Config:
        from_attributes = True

class CreatePost(PostBase):
    pass 

class Createuser(BaseModel):
    email : EmailStr
    password : str


class Login(BaseModel):
    email : EmailStr
    password : str

class TokenData(BaseModel):
    id : Optional[int] = None

class Token(BaseModel):
    access_token : str
    token_type : str

class Vote(BaseModel):

    post_id : int
    dir :int 
  
class PostOut(BaseModel):
    title:str
    content:str
    votes : int

    class config:
        from_attributes = True
    
# class VoteResponse(BaseModel):
#     post_id : int
#     dir :int 
#     message = str
#     # owner :UserResponse

#     class Config:
#         from_attributes = True


class PostOut(BaseModel):
    Post:PostResponse
    likes: int  

    class Config:
        orm_mode = True