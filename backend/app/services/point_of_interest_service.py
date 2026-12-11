from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from geoalchemy2.shape import from_shape
from shapely.geometry import Point

from app.models import PointOfInterest
from app.schemas import PointOfInterestCreate, POICategory
from app.repositories.point_of_interest_repository import PointOfInterestRepository
from app.repositories.campus_repository import CampusRepository
from app.repositories.building_repository import BuildingRepository


class PointOfInterestService:
    def __init__(self, db: Session):
        self.poi_repo = PointOfInterestRepository(db)
        self.campus_repo = CampusRepository(db)
        self.building_repo = BuildingRepository(db)

    def get_pois(
        self,
        campus_id: Optional[int] = None,
        category: Optional[POICategory] = None,
    ) -> List[PointOfInterest]:
        category_value = category.value if category else None
        return self.poi_repo.get_all(campus_id=campus_id, category=category_value)

    def get_poi_by_id(self, poi_id: int) -> PointOfInterest:
        poi = self.poi_repo.get_by_id(poi_id)
        if not poi:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Point d'intérêt introuvable",
            )
        return poi

    def create_poi(self, poi_data: PointOfInterestCreate) -> PointOfInterest:
        campus = self.campus_repo.get_by_id(poi_data.campus_id)
        if not campus:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Campus introuvable",
            )

        if poi_data.building_id is not None:
            building = self.building_repo.get_by_id_and_campus(
                building_id=poi_data.building_id,
                campus_id=poi_data.campus_id,
            )
            if not building:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Bâtiment introuvable ou n'appartenant pas au campus sélectionné",
                )

        point = Point(poi_data.longitude, poi_data.latitude)
        location_wkb = from_shape(point, srid=4326)

        raw_data = poi_data.model_dump(exclude={"longitude", "latitude"})
        new_poi = PointOfInterest(**raw_data, location=location_wkb)
        return self.poi_repo.create(new_poi)