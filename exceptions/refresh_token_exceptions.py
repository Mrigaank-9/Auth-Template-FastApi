from fastapi import HTTPException, status

class RefreshTokenInvalid(HTTPException):
    def __init__(self, status_code = status.HTTP_404_NOT_FOUND, detail = "Token Not Found or Invalid Token", headers = None):
        super().__init__(status_code, detail, headers)