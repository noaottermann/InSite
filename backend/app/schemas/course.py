from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class CourseBase(BaseModel):
    title: str
    teacher: Optional[str] = None
    start_time: datetime
    end_time: datetime
    room_id: int

class CourseCreate(CourseBase):
    pass

class CourseResponse(CourseBase):
    id: int

    model_config = ConfigDict(from_attributes=True)