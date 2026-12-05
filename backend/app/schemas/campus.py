from pydantic import BaseModel, ConfigDict
from typing import List
from .building import BuildingResponse

class CampusBase(BaseModel):
    name: str
    city: str

class CampusCreate(CampusBase):
    pass

class CampusResponse(CampusBase):
    id: int
    buildings: List[BuildingResponse] = []

    model_config = ConfigDict(from_attributes=True)
