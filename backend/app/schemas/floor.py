from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import List, Optional
from .room import RoomResponse

class FloorBase(BaseModel):
    level: int
    name: Optional[str] = None
    svg_plan_url: Optional[str] = None
    building_id: int = Field(..., gt=0)

    @field_validator("name", "svg_plan_url")
    @classmethod
    def strip_whitespace(cls, value: Optional[str]) -> Optional[str]:
        if value is not None:
            cleaned = value.strip()
            return cleaned if cleaned else None
        return value

class FloorCreate(FloorBase):
    pass

class FloorResponse(FloorBase):
    id: int

    model_config = ConfigDict(from_attributes=True)

class FloorDetailResponse(FloorResponse):
    rooms: List[RoomResponse] = []