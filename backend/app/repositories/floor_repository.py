from sqlalchemy.orm import Session
from typing import List, Optional
from app.models import Floor

class FloorRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, floor_id: int) -> Optional[Floor]:
        return self.db.query(Floor).filter(Floor.id == floor_id).first()

    def get_by_building_id(self, building_id: int) -> List[Floor]:
        return (
            self.db.query(Floor)
            .filter(Floor.building_id == building_id)
            .order_by(Floor.level.asc())
            .all()
        )

    def get_by_level_and_building(self, level: int, building_id: int) -> Optional[Floor]:
        return (
            self.db.query(Floor)
            .filter(Floor.level == level, Floor.building_id == building_id)
            .first()
        )

    def create(self, floor: Floor) -> Floor:
        self.db.add(floor)
        self.db.commit()
        self.db.refresh(floor)
        return floor