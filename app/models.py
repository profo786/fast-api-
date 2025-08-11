from sqlalchemy import Column, Integer, String, Boolean,text,ForeignKey
from .database import Base  
from sqlalchemy.orm import relationship
from sqlalchemy.sql.sqltypes import TIMESTAMP

class Post(Base):
    __tablename__ = "posts"  

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    created_at = Column(TIMESTAMP(timezone = True),nullable=True,server_default=text('now()'))
    published = Column(Boolean ,default=True)
    owner_id = Column(Integer ,ForeignKey("users.id" , ondelete="CASCADE") ,nullable=False )
    
    owner = relationship("User")


class User(Base):
    __tablename__= "users"
    id = Column(Integer , primary_key=True,index= True)
    email = Column(String,unique=True,nullable=False)
    password = Column(String,unique=True,nullable=False)
    created_at = Column(TIMESTAMP(timezone = True),nullable=True,server_default=text('now()'))

class Vote(Base):
    __tablename__ = "votes"
    post_id = Column(Integer , ForeignKey("posts.id", ondelete="CASCADE") ,primary_key=True)
    user_id = Column(Integer,ForeignKey("users.id",ondelete="CASCADE"),primary_key=True)
