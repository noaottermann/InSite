from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models import Room, Floor
from app.schemas import RoomCreate, RoomResponse

router = APIRouter(prefix="/rooms", tags=["Rooms"])

@router.post("/", response_model=RoomResponse)
def create_room(room: RoomCreate, db: Session = Depends(get_db)):
    floor = db.query(Floor).filter(Floor.id == room.floor_id).first()
    if not floor:
        raise HTTPException(status_code=404, detail="Étage introuvable")

    existing_room = db.query(Room).filter(
        Room.name == room.name,
        Room.floor_id == room.floor_id
    ).first()
    if existing_room:
        raise HTTPException(status_code=400, detail="Cette salle existe déjà à cet étage")

    db_room = Room(**room.model_dump())
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room

@router.get("/floor/{floor_id}", response_model=List[RoomResponse])
def get_rooms_by_floor(floor_id: int, db: Session = Depends(get_db)):
    return db.query(Room).filter(Room.floor_id == floor_id).all()
