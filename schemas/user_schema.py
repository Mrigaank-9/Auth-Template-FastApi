from pydantic import BaseModel, Field, EmailStr
from models.user import User

class UserBase(BaseModel):
    username : str = Field(...)
    email : EmailStr = Field(...)

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)
    
class UserLogin(BaseModel):
    username: str = Field(...)
    password : str = Field(..., min_length=8)
    
class UserRegisterResponse(BaseModel):
    details : str = "User Registered Successfully"
    
class UserLoginResponse(BaseModel):
    access_token : str = Field(...),
    refresh_token : str = Field(...),
    details : str = "User Logged in Successfully"
