from sqlalchemy.orm import Session
from schemas.user_schema import UserCreate, UserLogin
from security.password_hashing import PasswordManager
from exceptions.user_exceptions import UserAlreadyExists, UserNotFound, WrongCredentials
from repository.user_repo import UserRepository
from models.user import User
from security.jwt_manager import JWTManager
from schemas.refresh_token_schemas import RefreshTokenCreate, RefreshTokenReplace
from services.refresh_token_service import RefreshTokenService
from fastapi import Response
from core.constants import Constants

from exceptions.refresh_token_exceptions import RefreshTokenInvalid

class AuthService:
    
    def __init__(self):
        self.password_manager = PasswordManager()
        self.user_repo = UserRepository()
        self.jwt = JWTManager()
        self.refresh_token_service = RefreshTokenService()
        self.constants = Constants()
        
    def register(self, db: Session, data: UserCreate):
        
        user_by_username = self.user_repo.get_by_username(data.username, db)
        if user_by_username:
            raise UserAlreadyExists()

        user_by_email = self.user_repo.get_by_email(data.email, db)
        
        if user_by_email:
            raise UserAlreadyExists()
        
        hashed_password = self.password_manager.hash_password(data.password)
        
        new_user = User(
            username = data.username, 
            email = data.email,
            password = hashed_password
        )
        
        self.user_repo.add_user(new_user, db)
        return new_user
    
    def login(self, db:Session , data:UserLogin, response : Response):
        user : User = self.user_repo.get_by_username(data.username, db)
        if not user:
            raise UserNotFound()
        
        is_user : bool = self.password_manager.check_password(data.password, user.password)
        
        if not is_user:
            raise WrongCredentials()
        
        user_id = user.id 
        username = user.username
        
        access_token = self.jwt.create_access_token(user_id, username)
        refresh_token, expires_at = self.jwt.create_refresh_token(user_id)
        
        print(refresh_token)
        response.set_cookie(
            key="refresh_token",
            value = refresh_token,
            httponly=True,
            # secure=True,
            secure=False,
            max_age= 60 * 60 * 24 * int(self.constants.JWT_REFRESH_TOKEN_EXPIRATION_TIME),
            path = "/api/auth"
        )
        print(refresh_token)
        self.refresh_token_service.create_token(db, RefreshTokenCreate(
            user_id=user_id,
            refresh_token=refresh_token,
            expires_at= expires_at
        ),self.password_manager)
        
        return {
            "access_token" : access_token, 
            "refresh_token" : refresh_token
        }
        
    def login_by_refresh_token(self, db: Session, refresh_token: str, response:  Response):
        data: dict = self.jwt.decode_token(refresh_token)
        
        if not data["avl"]:
            raise RefreshTokenInvalid(data["msg"])
        user_id = data["_id"]
        user: User = self.user_repo.get_by_id(user_id, db)
        
        username = user.username        
        present_token = self.refresh_token_service.get_user_token_by_raw(db = db,  user_id=user_id, raw_token=refresh_token, password_manager=self.password_manager)
        if not present_token:
            raise RefreshTokenInvalid("Invalid Token")
        
        new_access_token = self.jwt.create_access_token(user_id, username)
        new_refresh_token, expire_at = self.jwt.create_refresh_token(user_id)
        
        self.refresh_token_service.replace_token(db, RefreshTokenReplace(
            user_id=user_id, 
            username = username,    
            expires_at=expire_at,
            refresh_token=new_refresh_token,
            prev_refresh_token=refresh_token,
        ),password_manager=self.password_manager)
        
        response.set_cookie(
            key="refresh_token",
            value = new_refresh_token,
            httponly=True,
            # secure=True,
            secure=False,
            max_age= 60 * 60 * 24 * int(self.constants.JWT_REFRESH_TOKEN_EXPIRATION_TIME),
            path = "/api/auth"
        )
        
        return {
            "access_token" : new_access_token, 
            "refresh_token" : new_refresh_token
        }
        