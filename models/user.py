from datetime import datetime, timezone
from core.database import Base
from sqlalchemy import String , Integer, DateTime 
from sqlalchemy.orm import Mapped , mapped_column, relationship

from typing import List

class User(Base):   
    
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String, nullable=False)
    created_at : Mapped[datetime] = mapped_column(DateTime, default=datetime.now(timezone.utc), nullable=False)
    updated_at : Mapped[datetime] = mapped_column(DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now())
    
    refresh_tokens : Mapped[List["RefreshToken"]] =  relationship("RefreshToken", back_populates="user")

