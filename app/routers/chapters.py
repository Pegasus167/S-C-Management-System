from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.course import Course
from app.models.chapter import Chapter
from app.schemas.chapter import ChapterCreate, ChapterOut
from app.auth.dependencies import get_current_user

router = APIRouter(prefix="/api/courses", tags=["Chapters"])


@router.post("/{course_id}/chapters", response_model=ChapterOut, status_code=201)
def add_chapter(
    course_id: str,
    payload: ChapterCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    course = db.query(Course).filter_by(id=course_id).first()

    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    if course.mentor_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not your course")

    chapter = Chapter(
        **payload.dict(),
        course_id=course_id
    )

    db.add(chapter)
    db.commit()
    db.refresh(chapter)
    return chapter


@router.get("/{course_id}/chapters", response_model=list[ChapterOut])
def get_chapters(
    course_id: str,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    course = db.query(Course).filter_by(id=course_id).first()

    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    return course.chapters
