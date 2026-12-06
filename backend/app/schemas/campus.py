from pydantic import BaseModel, ConfigDict, Field, field_validator
from typing import List, Any, Optional
from geoalchemy2.shape import to_shape
from shapely.geometry import mapping
from .building import BuildingResponse

class CampusBase(BaseModel):
    name: str = Field(..., min_length=1)
    city: str = Field(..., min_length=1)

    @field_validator("name", "city")
    @classmethod
    def strip_whitespace(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Ce champ ne peut pas être vide ou contenir uniquement des espaces.")
        return cleaned

class CampusCreate(CampusBase):
    center_coordinates: List[float] = Field(..., min_length=2, max_length=2)

class CampusResponse(CampusBase):
    id: int
    center: Optional[Any] = None

    model_config = ConfigDict(from_attributes=True)

    @field_validator("center", mode="before")
    @classmethod
    def serialize_center(cls, value: Any) -> Any:
        if value is not None and not isinstance(value, dict):
            return mapping(to_shape(value))
        return value

class CampusDetailResponse(CampusResponse):
    buildings: List[BuildingResponse] = []