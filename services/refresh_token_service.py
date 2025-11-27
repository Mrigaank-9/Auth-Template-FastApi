from sqlalchemy.orm import Session
from schemas.refresh_token_schemas import RefreshTokenCreate, RefreshTokenReplace
from security.password_hashing import PasswordManager 
from models.refresh_token import RefreshToken
from repository.refresh_token_repo import RefreshTokenRepository
from exceptions.refresh_token_exceptions import RefreshTokenInvalid

class RefreshTokenService:
    def __init__(self):
        self.refresh_token_repo = RefreshTokenRepository()
    
    def create_token(self, db: Session, data : RefreshTokenCreate, password_manager: PasswordManager):
        hashed_token =  password_manager.hash_password(data.refresh_token)
        new_token = RefreshToken(
            user_id = data.user_id,
            refresh_token = hashed_token,
            expires_at = data.expires_at
        )
        self.refresh_token_repo.add_new_token(db, new_token)
        db.refresh(new_token)
        return new_token
    
    def get_user_token_by_raw(self, db: Session, user_id: int, raw_token: str, password_manager: PasswordManager):
        tokens = db.query(RefreshToken).filter(
            RefreshToken.user_id == user_id,
            RefreshToken.is_deleted == False
        ).all()

        for token in tokens:
            if password_manager.check_password(raw_token, token.refresh_token):
                return token

        return None

    def replace_token(self, db: Session, data: RefreshTokenReplace, password_manager: PasswordManager):
        prev_token = self.get_user_token_by_raw(
            db=db,
            user_id=data.user_id,
            raw_token=data.prev_refresh_token,
            password_manager=password_manager
        )

        if not prev_token:
            raise RefreshTokenInvalid()

        try:
            prev_token.is_deleted = True
            db.add(prev_token)

            self.create_token(
                db,
                RefreshTokenCreate(
                    user_id = data.user_id,
                    refresh_token = data.refresh_token,
                    expires_at = data.expires_at
                ),
                password_manager
            )

            db.commit()
            return True
        except Exception as e :
            db.rollback()
            raise e