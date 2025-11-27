from pydantic import BaseModel, Field
from datetime import datetime

class RefreshTokenBase(BaseModel):
    refresh_token : str = Field(...)
    user_id : int = Field(...)
    expires_at : datetime  = Field(...)
    
class RefreshTokenCreate(RefreshTokenBase):
    pass

class RefreshTokenReplace(RefreshTokenBase):
    prev_refresh_token : str = Field(...)   

