from datetime import datetime, timezone

from sqlalchemy import String, DateTime, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from core.database import Base

class RefreshToken(Base):
    
    __tablename__ = "refresh_token_table"
    
    session_id : Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    refresh_token : Mapped[str] = mapped_column(String, nullable=False)
    user_id : Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)
    
    created_at : Mapped[datetime] = mapped_column(DateTime, default=datetime.now(timezone.utc), nullable=False)
    updated_at : Mapped[datetime] = mapped_column(DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now())

    is_deleted: Mapped[bool] = mapped_column(default=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime)

    user : Mapped["User"] = relationship("User", back_populates="refresh_tokens")
