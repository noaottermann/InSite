from enum import Enum
from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import List, Optional
from .course import CourseResponse

class RoomType(str, Enum):
    AMPHITHEATRE = "amphitheatre"
    TD = "td"
    TP = "tp"
    OFFICE = "office"
    MEETING_ROOM = "meeting_room"
    STUDY_ROOM = "study_room"
    OTHER = "other"

class RoomBase(BaseModel):
    name: str = Field(..., min_length=1)
    room_type: RoomType = RoomType.OTHER
    capacity: Optional[int] = Field(default=None, ge=1)
    equipments: List[str] = Field(default_factory=list)
    svg_element_id: Optional[str] = None
    floor_id: int = Field(..., gt=0)

    @field_validator("name", "svg_element_id")
    @classmethod
    def strip_whitespace(cls, value: Optional[str]) -> Optional[str]:
        if value is not None:
            cleaned = value.strip()
            return cleaned if cleaned else None
        return value

class RoomCreate(RoomBase):
    pass

class RoomResponse(RoomBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

class RoomDetailResponse(RoomResponse):
    courses: List[CourseResponse] = []