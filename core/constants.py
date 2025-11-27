import os
from dotenv import load_dotenv

load_dotenv()

class Constants:
    DB_URI = os.getenv("BASE_DB_URI")
    JWT_SECRET = os.getenv("JWT_SECRET")
    JWT_ACCESS_TOKEN_EXPIRATION_TIME = os.getenv("JWT_ACCESS_TOKEN_EXPIRATION_TIME")
    JWT_REFRESH_TOKEN_EXPIRATION_TIME = os.getenv("JWT_REFRESH_TOKEN_EXPIRATION_TIME")
    JWT_ALGORITHM = os.getenv("JWT_ALGORITHM")