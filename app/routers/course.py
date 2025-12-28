from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.course import Course
from app.schemas.course import CourseCreate, CourseOut
from app.auth.dependencies import get_current_user

router = APIRouter(prefix="/api/courses", tags=["Courses"])


@router.post("", response_model=CourseOut, status_code=201)
def create_course(
    payload: CourseCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user.role != "mentor":
        raise HTTPException(status_code=403, detail="Mentors only")

    course = Course(
        title=payload.title,
        description=payload.description,
        mentor_id=current_user.id
    )

    db.add(course)
    db.commit()
    db.refresh(course)
    return course


@router.get("/my", response_model=list[CourseOut])
def get_my_courses(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    if current_user.role != "mentor":
        raise HTTPException(status_code=403, detail="Mentors only")

    return db.query(Course).filter(
        Course.mentor_id == current_user.id
    ).all()
