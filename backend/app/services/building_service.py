from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from geoalchemy2.shape import from_shape
from shapely.geometry import Polygon

from app.models import Building
from app.schemas import BuildingCreate
from app.repositories.building_repository import BuildingRepository
from app.repositories.campus_repository import CampusRepository

class BuildingService:
    def __init__(self, db: Session):
        self.building_repo = BuildingRepository(db)
        self.campus_repo = CampusRepository(db)

    def get_all_buildings(self) -> List[Building]:
        return self.building_repo.get_all()

    def get_building_by_id(self, building_id: int) -> Building:
        building = self.building_repo.get_by_id(building_id)
        if not building:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Bâtiment introuvable"
            )
        return building

    def create_building(self, building_data: BuildingCreate) -> Building:
        campus = self.campus_repo.get_by_id(building_data.campus_id)
        if not campus:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Campus introuvable"
            )

        if self.building_repo.get_by_name_and_campus(building_data.name, building_data.campus_id):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ce bâtiment existe déjà sur ce campus"
            )

        if self.building_repo.get_by_code_and_campus(building_data.code, building_data.campus_id):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Ce code de bâtiment est déjà utilisé sur ce campus"
            )

        poly = Polygon(building_data.coordinates[0])
        geom_wkb = from_shape(poly, srid=4326)

        new_building = Building(
            name=building_data.name,
            code=building_data.code,
            campus_id=building_data.campus_id,
            geometry=geom_wkb
        )
        return self.building_repo.create(new_building)