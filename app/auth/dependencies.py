from app.auth.repository import UserRepository
from app.auth.service import AuthService

_repo = UserRepository()

def get_auth_service():
    return AuthService(_repo)
