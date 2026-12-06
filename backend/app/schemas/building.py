from pydantic import BaseModel, ConfigDict, field_validator, Field
from typing import List, Optional, Any
from geoalchemy2.shape import to_shape
from shapely.geometry import mapping

class BuildingBase(BaseModel):
    name: str = Field(..., min_length=1)
    code: str = Field(..., min_length=1)
    campus_id: int

class BuildingCreate(BuildingBase):
    coordinates: List[List[List[float]]]

    @field_validator("coordinates")
    @classmethod
    def validate_polygon(cls, value: List[List[List[float]]]) -> List[List[List[float]]]:
        if not value or not value[0] or len(value[0]) < 4:
            raise ValueError("Un polygone GeoJSON doit contenir un anneau extérieur d'au moins 4 points.")
        if value[0][0] != value[0][-1]:
            raise ValueError("Le polygone doit être fermé (le premier et le dernier point doivent être identiques).")
        return value
    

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