from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas import CampusCreate, CampusResponse, CampusDetailResponse
from app.services.campus_service import CampusService

router = APIRouter(prefix="/campuses", tags=["Campus"])

def get_campus_service(db: Session = Depends(get_db)) -> CampusService:
    return CampusService(db)

@router.post("/", response_model=CampusResponse, status_code=status.HTTP_201_CREATED)
def create_campus(
    campus: CampusCreate,
    service: CampusService = Depends(get_campus_service)
):
    return service.create_campus(campus)

@router.get("/", response_model=List[CampusResponse])
def get_campuses(service: CampusService = Depends(get_campus_service)):
    return service.get_all_campuses()

@router.get("/{campus_id}", response_model=CampusDetailResponse)
def get_campus(
    campus_id: int,
    service: CampusService = Depends(get_campus_service)
):
    return service.get_campus_by_id(campus_id)