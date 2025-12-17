from fastapi import FastAPI
from app.routers import auth

def create_app() -> FastAPI:
    app = FastAPI()
    app.include_router(auth.router)
    return app
