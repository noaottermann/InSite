from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from .course import CourseResponse

class RoomBase(BaseModel):
    name: str
    room_type: Optional[str] = None
    svg_element_id: Optional[str] = None
    floor_id: int

class RoomCreate(RoomBase):
    pass

class RoomResponse(RoomBase):
    id: int
    courses: List[CourseResponse] = []

    model_config = ConfigDict(from_attributes=True)