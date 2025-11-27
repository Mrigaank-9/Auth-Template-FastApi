from fastapi import FastAPI
from controllers.auth_controller import AuthController 

app = FastAPI()


app.include_router(AuthController.router)
