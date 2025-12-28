from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class CourseCreate(BaseModel):
    title: str
    description: str


class CourseOut(BaseModel):
    id: str
    title: str
    description: str
    mentor_id: str
    created_at: datetime

    class Config:
        from_attributes = True
