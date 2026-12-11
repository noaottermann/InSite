from sqlalchemy.orm import Session
from typing import List, Optional
from app.models import Room

class RoomRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, room_id: int) -> Optional[Room]:
        return self.db.query(Room).filter(Room.id == room_id).first()

    def get_by_floor_id(self, floor_id: int) -> List[Room]:
        return (
            self.db.query(Room)
            .filter(Room.floor_id == floor_id)
            .order_by(Room.name.asc())
            .all()
        )

    def get_by_name_and_floor(self, name: str, floor_id: int) -> Optional[Room]:
        return (
            self.db.query(Room)
            .filter(Room.name == name, Room.floor_id == floor_id)
            .first()
        )

    def get_by_svg_and_floor(self, svg_element_id: str, floor_id: int) -> Optional[Room]:
        return (
            self.db.query(Room)
            .filter(Room.svg_element_id == svg_element_id, Room.floor_id == floor_id)
            .first()
        )

    def create(self, room: Room) -> Room:
        self.db.add(room)
        self.db.commit()
        self.db.refresh(room)
        return room