from fastapi import APIRouter, status, Depends , Response , Cookie , HTTPException
from schemas.user_schema import UserRegisterResponse, UserCreate, UserLogin, UserLoginResponse
from sqlalchemy.orm import Session

from core.database import get_db
from services.auth_service import AuthService
from core.constants import Constants

class AuthController:
    router = APIRouter(prefix="/api/auth", tags = ["auth"])
    
    @router.post("/register", response_model=UserRegisterResponse, status_code=status.HTTP_201_CREATED)
    def register(data: UserCreate, session : Session = Depends(get_db), auth_service : AuthService = Depends(AuthService)):
        return auth_service.register(session, data)
        
    @router.post("/login", response_model=UserLoginResponse, status_code=status.HTTP_200_OK)
    def login(data: UserLogin , response : Response, session : Session = Depends(get_db), auth_service : AuthService = Depends(AuthService)):
        return auth_service.login(session, data, response)
    
    @router.post("/refresh", response_model=UserLoginResponse, status_code=status.HTTP_200_OK)
    def login_by_refresh(response: Response,session : Session = Depends(get_db), auth_service : AuthService = Depends(AuthService), refresh_token : str | None = Cookie(default=None)):
        if refresh_token is None:
            raise HTTPException(status_code=401, detail="Missing refresh token")
        
        return auth_service.login_by_refresh_token(session, refresh_token,response)
    
    