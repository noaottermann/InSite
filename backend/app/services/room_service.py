from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.models import Room
from app.schemas import RoomCreate
from app.repositories.room_repository import RoomRepository
from app.repositories.floor_repository import FloorRepository

class RoomService:
    def __init__(self, db: Session):
        self.room_repo = RoomRepository(db)
        self.floor_repo = FloorRepository(db)

    def get_room_by_id(self, room_id: int) -> Room:
        room = self.room_repo.get_by_id(room_id)
        if not room:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Salle introuvable"
            )
        return room

    def get_rooms_by_floor(self, floor_id: int) -> List[Room]:
        floor = self.floor_repo.get_by_id(floor_id)
        if not floor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Étage introuvable"
            )
        return self.room_repo.get_by_floor_id(floor_id)

    def create_room(self, room_data: RoomCreate) -> Room:
        floor = self.floor_repo.get_by_id(room_data.floor_id)
        if not floor:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Étage introuvable"
            )

        if self.room_repo.get_by_name_and_floor(room_data.name, room_data.floor_id):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cette salle existe déjà à cet étage"
            )

        if room_data.svg_element_id:
            if self.room_repo.get_by_svg_and_floor(room_data.svg_element_id, room_data.floor_id):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Cet identifiant SVG est déjà attribué à une autre salle de cet étage"
                )

        new_room = Room(**room_data.model_dump())
        return self.room_repo.create(new_room)