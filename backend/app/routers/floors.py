from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas import FloorCreate, FloorResponse, FloorDetailResponse
from app.services.floor_service import FloorService

router = APIRouter(prefix="/floors", tags=["Floors"])

def get_floor_service(db: Session = Depends(get_db)) -> FloorService:
    return FloorService(db)

@router.post("/", response_model=FloorResponse, status_code=status.HTTP_201_CREATED)
def create_floor(
    floor: FloorCreate,
    service: FloorService = Depends(get_floor_service)
):
    return service.create_floor(floor)

@router.get("/building/{building_id}", response_model=List[FloorResponse])
def get_floors_by_building(
    building_id: int,
    service: FloorService = Depends(get_floor_service)
):
    return service.get_floors_by_building(building_id)

@router.get("/{floor_id}", response_model=FloorDetailResponse)
def get_floor(
    floor_id: int,
    service: FloorService = Depends(get_floor_service)
):
    return service.get_floor_by_id(floor_id)