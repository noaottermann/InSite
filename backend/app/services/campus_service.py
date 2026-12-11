from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from geoalchemy2.shape import from_shape
from shapely.geometry import Point

from app.models import Campus
from app.schemas import CampusCreate
from app.repositories.campus_repository import CampusRepository

class CampusService:
    def __init__(self, db: Session):
        self.campus_repo = CampusRepository(db)

    def get_all_campuses(self) -> List[Campus]:
        return self.campus_repo.get_all()

    def get_campus_by_id(self, campus_id: int) -> Campus:
        campus = self.campus_repo.get_by_id(campus_id)
        if not campus:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Campus introuvable"
            )
        return campus

    def create_campus(self, campus_data: CampusCreate) -> Campus:
        if self.campus_repo.get_by_name(campus_data.name):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ce campus existe déjà"
            )
        
        point = Point(campus_data.center_coordinates)
        geom_wkb = from_shape(point, srid=4326)

        campus_dict = campus_data.model_dump(exclude={"center"})
        new_campus = Campus(
            **campus_dict,
            center=geom_wkb
        )
        return self.campus_repo.create(new_campus)