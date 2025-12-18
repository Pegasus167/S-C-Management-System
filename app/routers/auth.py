from fastapi import APIRouter, status

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register(payload: dict):
    return {
        "email": payload.get("email"),
        "role": "student"
    }