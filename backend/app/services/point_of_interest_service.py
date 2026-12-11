from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from geoalchemy2.shape import from_shape
from shapely.geometry import Point

from app.models import PointOfInterest
from app.schemas import PointOfInterestCreate, PointOfInterestCategory
from app.repositories.point_of_interest_repository import PointOfInterestRepository
from app.repositories.campus_repository import CampusRepository
from app.repositories.building_repository import BuildingRepository


class PointOfInterestService:
    def __init__(self, db: Session):
        self.point_of_interest_repository = PointOfInterestRepository(db)
        self.campus_repo = CampusRepository(db)
        self.building_repo = BuildingRepository(db)

    def get_points_of_interest(
        self,
        campus_id: Optional[int] = None,
        category: Optional[PointOfInterestCategory] = None,
    ) -> List[PointOfInterest]:
        category_value = category.value if category else None
        return self.point_of_interest_repository.get_all(campus_id=campus_id, category=category_value)

    def get_point_of_interest_by_id(self, point_of_interest_id: int) -> PointOfInterest:
        point_of_interest = self.point_of_interest_repository.get_by_id(point_of_interest_id)
        if not point_of_interest:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Point d'intérêt introuvable",
            )
        return point_of_interest

    def create_point_of_interest(self, point_of_interest_data: PointOfInterestCreate) -> PointOfInterest:
        campus = self.campus_repo.get_by_id(point_of_interest_data.campus_id)
        if not campus:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Campus introuvable",
            )

        if point_of_interest_data.building_id is not None:
            building = self.building_repo.get_by_id_and_campus(
                building_id=point_of_interest_data.building_id,
                campus_id=point_of_interest_data.campus_id,
            )
            if not building:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Bâtiment introuvable ou n'appartenant pas au campus sélectionné",
                )

        point = Point(point_of_interest_data.longitude, point_of_interest_data.latitude)
        location_wkb = from_shape(point, srid=4326)

        raw_data = point_of_interest_data.model_dump(exclude={"longitude", "latitude"})
        new_point_of_interest = PointOfInterest(**raw_data, location=location_wkb)
        return self.point_of_interest_repository.create(new_point_of_interest)
