from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.models import Floor
from app.schemas import FloorCreate
from app.repositories.floor_repository import FloorRepository
from app.repositories.building_repository import BuildingRepository

class FloorService:
    def __init__(self, db: Session):
        self.floor_repo = FloorRepository(db)
        self.building_repo = BuildingRepository(db)

    def get_floor_by_id(self, floor_id: int) -> Floor:
        floor = self.floor_repo.get_by_id(floor_id)
        if not floor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Étage introuvable"
            )
        return floor

    def get_floors_by_building(self, building_id: int) -> List[Floor]:
        building = self.building_repo.get_by_id(building_id)
        if not building:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Bâtiment introuvable"
            )
        return self.floor_repo.get_by_building_id(building_id)

    def create_floor(self, floor_data: FloorCreate) -> Floor:
        building = self.building_repo.get_by_id(floor_data.building_id)
        if not building:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Bâtiment introuvable"
            )

        if self.floor_repo.get_by_level_and_building(floor_data.level, floor_data.building_id):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cet étage existe déjà dans ce bâtiment"
            )

        new_floor = Floor(**floor_data.model_dump())
        return self.floor_repo.create(new_floor)