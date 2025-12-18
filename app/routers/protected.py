from fastapi import APIRouter, Depends
from app.core.dependencies import require_role

router = APIRouter(prefix="/protected", tags=["protected"])


@router.get("/student")
def student_route(user=Depends(require_role("student"))):
    return {"message": "student access granted"}


@router.get("/mentor")
def mentor_route(user=Depends(require_role("mentor"))):
    return {"message": "mentor access granted"}
