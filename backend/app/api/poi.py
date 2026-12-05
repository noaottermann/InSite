from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from geoalchemy2.shape import from_shape
from shapely.geometry import Point

from app.core.database import get_db
from app.models import PointOfInterest
from app.schemas import PointOfInterestCreate, PointOfInterestResponse

router = APIRouter(prefix="/pois", tags=["Points d'Intérêt"])

@router.post("/", response_model=PointOfInterestResponse)
def create_poi(poi: PointOfInterestCreate, db: Session = Depends(get_db)):
    point = Point(poi.longitude, poi.latitude)
    location_wkb = from_shape(point, srid=4326)

    # Exclut longitude et latitude avant de créer l'objet SQLAlchemy
    poi_data = poi.model_dump(exclude={"longitude", "latitude"})
    db_poi = PointOfInterest(**poi_data, location=location_wkb)
    
    db.add(db_poi)
    db.commit()
    db.refresh(db_poi)
    return db_poi

@router.get("/", response_model=List[PointOfInterestResponse])
def get_pois(db: Session = Depends(get_db)):
    return db.query(PointOfInterest).all()
