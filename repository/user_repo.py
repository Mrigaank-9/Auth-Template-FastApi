from sqlalchemy.orm import Session
from models.user import User
from typing import Optional

class UserRepository:
    
    def __init__(self):
        pass
        
    def get_by_username(self, username: str, db: Session) -> Optional[User]:
        return db.query(User).filter(User.username==username).scalar()
    
    def get_by_id(self, user_id: int, db: Session) -> Optional[User]:
        return db.query(User).filter(User.id==user_id).scalar()
    
    def get_by_email(self, email: str, db:Session) -> Optional[User]:
        return db.query(User).filter(User.email == email).scalar()
    
    def add_user(self, new_user: User, db: Session):
        try:
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
        except Exception as e:
            raise e