
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column,Integer,String,Boolean,ForeignKey
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from sqlalchemy.orm import Relationship
from pydantic import EmailStr

Base = declarative_base()

class Post(Base):

    __tablename__ = "posts"

    id = Column(Integer,primary_key=True,nullable=False)
    title = Column(String,nullable=False)
    content = Column(String,nullable=False)
    is_posted = Column(Boolean,default=True)
    created_at = Column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))
    user_id  = Column(Integer,ForeignKey('users.id',ondelete="CASCADE"),nullable=False)
    
    owner = Relationship("User")

    
class User(Base):

    __tablename__ = "users"

    id = Column(Integer,primary_key=True,nullable=False)
    email = Column(String,unique=True,nullable=True)
    password = Column(String,nullable=True)
    created_at = Column(TIMESTAMP(timezone=True),nullable=True,server_default=text('now()'))
    mobile_no = Column(String)

class Vote(Base):
    __tablename__ = 'likes'

    user_id = Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),primary_key=True)
    post_id = Column(Integer,ForeignKey("posts.id",ondelete="CASCADE"),primary_key=True)






