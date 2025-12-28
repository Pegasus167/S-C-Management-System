from sqlalchemy import Column, String, Text, Integer, ForeignKey
from sqlalchemy.orm import relationship
import uuid

from app.db.base import Base


class Chapter(Base):
    __tablename__ = "chapters"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    image_url = Column(String, nullable=True)
    video_url = Column(String, nullable=False)
    sequence_order = Column(Integer, nullable=False)

    course_id = Column(String, ForeignKey("courses.id"), nullable=False)

    course = relationship("Course", back_populates="chapters")
