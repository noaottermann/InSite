from pydantic import BaseModel, ConfigDict, field_validator
from typing import List, Optional, Any
from geoalchemy2.shape import to_shape
from shapely.geometry import mapping

class BuildingBase(BaseModel):
    name: str
    code: Optional[str] = None
    campus_id: int

class BuildingCreate(BuildingBase):
    coordinates: List[List[List[float]]] # coordonnées GPS

class BuildingResponse(BuildingBase):
    id: int
    geometry: Optional[Any] = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("geometry", mode="before")
    @classmethod
    def serialize_geometry(cls, value: Any) -> Any:
        if value is not None and not isinstance(value, dict):
            return mapping(to_shape(value))
        return value