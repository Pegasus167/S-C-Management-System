from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.auth.routes import router as auth_router
from app.routers.protected import router as protected_router
from app.routers.course import router as courses_router
from app.routers.chapters import router as chapters_router


def create_app():
    app = FastAPI()

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(auth_router)
    app.include_router(protected_router)
    app.include_router(courses_router)
    app.include_router(chapters_router)

    return app
