from enum import Enum
from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import Optional, Any
from geoalchemy2.shape import to_shape
from shapely.geometry import mapping

class PointOfInterestCategory(str, Enum):
    TOILET = "toilet"
    VENDING_MACHINE = "vending_machine"
    PRINTER = "printer"
    WATER_FOUNTAIN = "water_fountain"
    CAFETERIA = "cafeteria"
    LIBRARY = "library"
    ADMINISTRATION = "administration"
    OTHER = "other"

class PointOfInterestBase(BaseModel):
    name: str = Field(..., min_length=1)
    category: PointOfInterestCategory
    campus_id: int = Field(..., gt=0)
    building_id: Optional[int] = Field(default=None, gt=0)

    @field_validator("name")
    @classmethod
    def strip_whitespace(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Le nom ne peut pas être vide.")
        return cleaned

class PointOfInterestCreate(PointOfInterestBase):
    longitude: float = Field(..., ge=-180.0, le=180.0)
    latitude: float = Field(..., ge=-90.0, le=90.0)

class PointOfInterestResponse(PointOfInterestBase):
    id: int
    location: Any

    model_config = ConfigDict(from_attributes=True)

    @field_validator("location", mode="before")
    @classmethod
    def serialize_location(cls, value: Any) -> Any:
        if value is not None and not isinstance(value, dict):
            return mapping(to_shape(value))
        return value
