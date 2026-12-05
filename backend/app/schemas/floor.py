from pydantic import BaseModel, ConfigDict
from typing import List, Optional
from .room import RoomResponse

class FloorBase(BaseModel):
    level: int
    name: Optional[str] = None
    svg_plan_url: Optional[str] = None
    building_id: int

class FloorCreate(FloorBase):
    pass

class FloorResponse(FloorBase):
    id: int
    rooms: List[RoomResponse] = []

    model_config = ConfigDict(from_attributes=True)