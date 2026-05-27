from sqlalchemy import Column, Integer, String, Boolean
from ..config.db import Base

class UserSchema(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    age = Column(Integer)
    has_email = Column(Boolean, default=False, nullable=False)

