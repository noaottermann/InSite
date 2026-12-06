from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from geoalchemy2.shape import from_shape
from shapely.geometry import Polygon

from app.core.database import get_db
from app.models import Building, Campus
from app.schemas import BuildingCreate, BuildingResponse

router = APIRouter(prefix="/buildings", tags=["Buildings"])

@router.post("/", response_model=BuildingResponse)
def create_building(building: BuildingCreate, db: Session = Depends(get_db)):
    campus = db.query(Campus).filter(Campus.id == building.campus_id).first()
    if not campus:
        raise HTTPException(status_code=404, detail="Campus introuvable")

    existing_name = db.query(Building).filter(
        Building.name == building.name,
        Building.campus_id == building.campus_id
    ).first()
    if existing_name:
        raise HTTPException(status_code=400, detail="Ce bâtiment existe déjà sur ce campus")

    if building.code:
        existing_code = db.query(Building).filter(
            Building.code == building.code,
            Building.campus_id == building.campus_id
        ).first()
        if existing_code:
            raise HTTPException(status_code=400, detail="Ce code de bâtiment est déjà utilisé sur ce campus")

    poly = Polygon(building.coordinates[0])
    geom_wkb = from_shape(poly, srid=4326)

    db_building = Building(
        name=building.name,
        code=building.code,
        campus_id=building.campus_id,
        geometry=geom_wkb
    )
    db.add(db_building)
    db.commit()
    db.refresh(db_building)
    return db_building

@router.get("/", response_model=List[BuildingResponse])
def get_buildings(db: Session = Depends(get_db)):
    return db.query(Building).all()
