from pydantic import BaseModel
from typing import Optional


class ChapterCreate(BaseModel):
    title: str
    description: str
    image_url: Optional[str] = None
    video_url: str
    sequence_order: int


class ChapterOut(ChapterCreate):
    id: str

    class Config:
        from_attributes = True
