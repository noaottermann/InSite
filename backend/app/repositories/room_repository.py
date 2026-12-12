from sqlalchemy.orm import Session
from sqlalchemy import select
from datetime import datetime
from typing import List, Optional
from app.models import Room, Building, Floor, Course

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

    def get_available_rooms(
        self,
        start_time: datetime,
        end_time: datetime,
        campus_id: Optional[int] = None,
        building_id: Optional[int] = None,
        min_capacity: Optional[int] = None,
    ) -> List[Room]:
        busy_rooms_subquery = (
            select(Course.room_id)
            .where(
                Course.room_id.is_not(None),
                Course.start_time < end_time,
                Course.end_time > start_time,
            )
        )

        stmt = (
            select(Room)
            .join(Room.floor)
            .join(Floor.building)
            .where(Room.id.not_in(busy_rooms_subquery))
        )

        if campus_id is not None:
            stmt = stmt.where(Building.campus_id == campus_id)

        if building_id is not None:
            stmt = stmt.where(Building.id == building_id)

        if min_capacity is not None:
            stmt = stmt.where(Room.capacity >= min_capacity)

        stmt = stmt.order_by(Building.code.asc(), Room.name.asc())
        
        return list(self.db.scalars(stmt).all())


    def create(self, room: Room) -> Room:
        self.db.add(room)
        self.db.commit()
        self.db.refresh(room)
        return room