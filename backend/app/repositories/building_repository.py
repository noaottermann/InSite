from sqlalchemy.orm import Session
from typing import List, Optional
from app.models import Building

class BuildingRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> List[Building]:
        return self.db.query(Building).all()

    def get_by_id(self, building_id: int) -> Optional[Building]:
        return self.db.query(Building).filter(Building.id == building_id).first()

    def get_by_name_and_campus(self, name: str, campus_id: int) -> Optional[Building]:
        return (
            self.db.query(Building)
            .filter(Building.name == name, Building.campus_id == campus_id)
            .first()
        )

    def get_by_code_and_campus(self, code: str, campus_id: int) -> Optional[Building]:
        return (
            self.db.query(Building)
            .filter(Building.code == code, Building.campus_id == campus_id)
            .first()
        )

    def get_by_id_and_campus(self, building_id: int, campus_id: int) -> Optional[Building]:
        return (
            self.db.query(Building)
            .filter(Building.id == building_id, Building.campus_id == campus_id)
            .first()
        )

    def create(self, building: Building) -> Building:
        self.db.add(building)
        self.db.commit()
        self.db.refresh(building)
        return building