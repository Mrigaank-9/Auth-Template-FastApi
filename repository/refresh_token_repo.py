from sqlalchemy.orm import Session
from models.refresh_token import RefreshToken

class RefreshTokenRepository:
    
    def add_new_token(self, db: Session, token: RefreshToken):
        try:
            db.add(token)
            db.commit()
        except Exception as e:
            raise e 
        
        