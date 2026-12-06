from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from geoalchemy2.shape import from_shape
from shapely.geometry import Point

from app.core.database import get_db
from app.models import PointOfInterest, Campus, Building
from app.schemas import PointOfInterestCreate, PointOfInterestResponse, POICategory

router = APIRouter(prefix="/pois", tags=["POIs"])

@router.post("/", response_model=PointOfInterestResponse, status_code=status.HTTP_201_CREATED)
def create_poi(poi: PointOfInterestCreate, db: Session = Depends(get_db)):
    campus = db.query(Campus).filter(Campus.id == poi.campus_id).first()
    if not campus:
        raise HTTPException(status_code=404, detail="Campus introuvable")

    if poi.building_id is not None:
        building = db.query(Building).filter(
            Building.id == poi.building_id,
            Building.campus_id == poi.campus_id
        ).first()
        if not building:
            raise HTTPException(
                status_code=400,
                detail="Bâtiment introuvable ou n'appartenant pas au campus sélectionné"
            )

    point = Point(poi.longitude, poi.latitude)
    location_wkb = from_shape(point, srid=4326)

    poi_data = poi.model_dump(exclude={"longitude", "latitude"})
    db_poi = PointOfInterest(**poi_data, location=location_wkb)
    
    db.add(db_poi)
    db.commit()
    db.refresh(db_poi)
    return db_poi

@router.get("/", response_model=List[PointOfInterestResponse])
def get_pois(
    campus_id: Optional[int] = None,
    category: Optional[POICategory] = None,
    db: Session = Depends(get_db)
):
    query = db.query(PointOfInterest)
    if campus_id is not None:
        query = query.filter(PointOfInterest.campus_id == campus_id)
    if category is not None:
        query = query.filter(PointOfInterest.category == category.value)
    return query.all()