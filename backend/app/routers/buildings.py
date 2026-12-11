from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas import BuildingCreate, BuildingResponse
from app.services.building_service import BuildingService

router = APIRouter(prefix="/buildings", tags=["Buildings"])

def get_building_service(db: Session = Depends(get_db)) -> BuildingService:
    return BuildingService(db)

@router.post("/", response_model=BuildingResponse, status_code=status.HTTP_201_CREATED)
def create_building(
    building: BuildingCreate,
    service: BuildingService = Depends(get_building_service)
):
    return service.create_building(building)

@router.get("/", response_model=List[BuildingResponse])
def get_buildings(service: BuildingService = Depends(get_building_service)):
    return service.get_all_buildings()

@router.get("/{building_id}", response_model=BuildingResponse)
def get_building(
    building_id: int,
    service: BuildingService = Depends(get_building_service)
):
    return service.get_building_by_id(building_id)