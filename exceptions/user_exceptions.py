from fastapi import HTTPException, status

class UserAlreadyExists(HTTPException):
    def __init__(self, status_code = status.HTTP_405_METHOD_NOT_ALLOWED, detail = "User Already Exists", headers = None):
        super().__init__(status_code, detail, headers)
        
class UserNotFound(HTTPException):
    def __init__(self, status_code = status.HTTP_404_NOT_FOUND, detail = "User Doesn't Exists", headers = None):
        super().__init__(status_code, detail, headers)
        
class WrongCredentials(HTTPException):
    def __init__(self, status_code = status.HTTP_401_UNAUTHORIZED, detail = "Incorrect Password", headers = None):
        super().__init__(status_code, detail, headers)
        
    