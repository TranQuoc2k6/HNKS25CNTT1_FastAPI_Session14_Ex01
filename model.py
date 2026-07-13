from database import Base
from sqlalchemy import Column,Integer,String
class Books(Base):
    __tablename__ = "books"

    id = Column(Integer,primary_key=True,autoincrement=True)
    title = Column(String(50),nullable=False)
    author = Column(String(50),nullable=False)
    category = Column(String(50),nullable=False)
    