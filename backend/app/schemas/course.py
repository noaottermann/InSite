from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator
from typing import Optional
from datetime import datetime

class CourseBase(BaseModel):
    title: str = Field(..., min_length=1)
    teacher: Optional[str] = None
    start_time: datetime
    end_time: datetime
    room_id: int = Field(..., gt=0)

    @field_validator("title", "teacher")
    @classmethod
    def strip_whitespace(cls, value: Optional[str]) -> Optional[str]:
        if value is not None:
            cleaned = value.strip()
            return cleaned if cleaned else None
        return value

    @model_validator(mode="after")
    def check_time_order(self) -> "CourseBase":
        if self.end_time <= self.start_time:
            raise ValueError("L'heure de fin du cours doit être postérieure à l'heure de début.")
        return self

class CourseCreate(CourseBase):
    external_id: Optional[str] = None

class CourseResponse(CourseBase):
    id: int
    external_id: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)