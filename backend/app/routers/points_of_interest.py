from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List, Optional

from app.core.database import get_db
from app.schemas import PointOfInterestCreate, PointOfInterestResponse, POICategory
from app.services.point_of_interest_service import PointOfInterestService

router = APIRouter(prefix="/pois", tags=["POIs"])

def get_poi_service(db: Session = Depends(get_db)) -> PointOfInterestService:
    return PointOfInterestService(db)

@router.post("/", response_model=PointOfInterestResponse, status_code=status.HTTP_201_CREATED)
def create_poi(
    poi: PointOfInterestCreate,
    service: PointOfInterestService = Depends(get_poi_service)
):
    return service.create_poi(poi)

@router.get("/", response_model=List[PointOfInterestResponse])
def get_pois(
    campus_id: Optional[int] = None,
    category: Optional[POICategory] = None,
    service: PointOfInterestService = Depends(get_poi_service)
):
    return service.get_pois(campus_id=campus_id, category=category)

@router.get("/{poi_id}", response_model=PointOfInterestResponse)
def get_poi(
    poi_id: int,
    service: PointOfInterestService = Depends(get_poi_service)
):
    return service.get_poi_by_id(poi_id)