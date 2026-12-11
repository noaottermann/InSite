from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.schemas import PointOfInterestCreate, PointOfInterestResponse, PointOfInterestCategory
from app.services.point_of_interest_service import PointOfInterestService

router = APIRouter(prefix="/points-of-interest", tags=["Points of interest"])

def get_point_of_interest_service(db: Session = Depends(get_db)) -> PointOfInterestService:
    return PointOfInterestService(db)

@router.post("/", response_model=PointOfInterestResponse, status_code=status.HTTP_201_CREATED)
def create_point_of_interest(
    point_of_interest: PointOfInterestCreate,
    service: PointOfInterestService = Depends(get_point_of_interest_service)
):
    return service.create_point_of_interest(point_of_interest)

@router.get("/", response_model=List[PointOfInterestResponse])
def get_points_of_interest(
    campus_id: Optional[int] = None,
    category: Optional[PointOfInterestCategory] = None,
    service: PointOfInterestService = Depends(get_point_of_interest_service)
):
    return service.get_points_of_interest(campus_id=campus_id, category=category)

@router.get("/{point_of_interest_id}", response_model=PointOfInterestResponse)
def get_point_of_interest(
    point_of_interest_id: int,
    service: PointOfInterestService = Depends(get_point_of_interest_service)
):
    return service.get_point_of_interest_by_id(point_of_interest_id)
