from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models import Floor, Building
from app.schemas import FloorCreate, FloorResponse, FloorDetailResponse

router = APIRouter(prefix="/floors", tags=["Floors"])

@router.post("/", response_model=FloorResponse, status_code=status.HTTP_201_CREATED)
def create_floor(floor: FloorCreate, db: Session = Depends(get_db)):
    building = db.query(Building).filter(Building.id == floor.building_id).first()
    if not building:
        raise HTTPException(status_code=404, detail="Bâtiment introuvable")

    existing_floor = db.query(Floor).filter(
        Floor.level == floor.level,
        Floor.building_id == floor.building_id
    ).first()
    if existing_floor:
        raise HTTPException(status_code=400, detail="Cet étage existe déjà dans ce bâtiment")

    db_floor = Floor(**floor.model_dump())
    db.add(db_floor)
    db.commit()
    db.refresh(db_floor)
    return db_floor

@router.get("/building/{building_id}", response_model=List[FloorResponse])
def get_floors_by_building(building_id: int, db: Session = Depends(get_db)):
    building = db.query(Building).filter(Building.id == building_id).first()
    if not building:
        raise HTTPException(status_code=404, detail="Bâtiment introuvable")
    return (
        db.query(Floor)
        .filter(Floor.building_id == building_id)
        .order_by(Floor.level.asc())
        .all()
    )

@router.get("/{floor_id}", response_model=FloorDetailResponse)
def get_floor(floor_id: int, db: Session = Depends(get_db)):
    floor = db.query(Floor).filter(Floor.id == floor_id).first()
    if not floor:
        raise HTTPException(status_code=404, detail="Étage introuvable")
    return floor