from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from geoalchemy2.shape import from_shape
from shapely.geometry import Point

from app.core.database import get_db
from app.models import Campus
from app.schemas import CampusCreate, CampusResponse, CampusDetailResponse

router = APIRouter(prefix="/campuses", tags=["Campus"])

@router.post("/", response_model=CampusResponse, status_code=status.HTTP_201_CREATED)
def create_campus(campus: CampusCreate, db: Session = Depends(get_db)):
    existing = db.query(Campus).filter(Campus.name == campus.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Ce campus existe déjà")

    point = Point(campus.center_coordinates)
    geom_wkb = from_shape(point, srid=4326)

    db_campus = Campus(
        name=campus.name,
        city=campus.city,
        center=geom_wkb
    )
    db.add(db_campus)
    db.commit()
    db.refresh(db_campus)
    return db_campus

@router.get("/", response_model=List[CampusResponse])
def get_campuses(db: Session = Depends(get_db)):
    return db.query(Campus).all()

@router.get("/{campus_id}", response_model=CampusDetailResponse)
def get_campus(campus_id: int, db: Session = Depends(get_db)):
    campus = db.query(Campus).filter(Campus.id == campus_id).first()
    if not campus:
        raise HTTPException(status_code=404, detail="Campus introuvable")
    return campus