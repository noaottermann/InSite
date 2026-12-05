from pydantic import BaseModel, ConfigDict, field_validator
from typing import Optional, Any
from geoalchemy2.shape import to_shape
from shapely.geometry import mapping

class PointOfInterestBase(BaseModel):
    name: str
    category: Optional[str] = None
    campus_id: int
    building_id: Optional[int] = None

class PointOfInterestCreate(PointOfInterestBase):
    longitude: float
    latitude: float

class PointOfInterestResponse(PointOfInterestBase):
    id: int
    location: Optional[Any] = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("location", mode="before")
    @classmethod
    def serialize_location(cls, value: Any) -> Any:
        if value is not None and not isinstance(value, dict):
            return mapping(to_shape(value))
        return value