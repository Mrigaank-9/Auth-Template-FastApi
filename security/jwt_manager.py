from jose import jwt
from jose.exceptions import ExpiredSignatureError, JOSEError
from core.constants import Constants
from datetime import datetime, timedelta, timezone

class JWTManager:
    def __init__(self):
        self.expiration_time_access_token : int= int(Constants.JWT_ACCESS_TOKEN_EXPIRATION_TIME)
        self.expiration_time_refresh_token :int = int(Constants.JWT_REFRESH_TOKEN_EXPIRATION_TIME)
        self.secret :str = Constants.JWT_SECRET
        self.algorithm : str = Constants.JWT_ALGORITHM
        
    def create_access_token(self, user_id: int, username : str, role: str = 'user'):
        expire_time = datetime.now(timezone.utc) +  timedelta(minutes=self.expiration_time_access_token)
        payload = {
            '_id' : user_id, 
            'username' : username,
            'role' : role,
            'exp' : expire_time
        }
        
        encoded_token = jwt.encode(payload,self.secret,algorithm=self.algorithm)
        return encoded_token
    
    def decode_token(self, token:str):
        try : 
            claims = jwt.decode(token,self.secret, algorithms=[self.algorithm])
            claims["avl"] = True
        except ExpiredSignatureError:
            return {
                "avl" : False,
                "msg" : "Token Expired"
            }
        except JOSEError as e:
            return {
                "avl": False, 
                "msg" : e
            }
        
        return claims
    
    def create_refresh_token(self, user_id: int):
        expire_time = datetime.now(timezone.utc) + timedelta(days=self.expiration_time_refresh_token) 
        payload = {
            "_id" : user_id, 
            "exp" : expire_time
        }
        
        return jwt.encode(payload, self.secret, algorithm=self.algorithm) , expire_time