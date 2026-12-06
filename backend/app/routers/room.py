from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models import Room, Floor
from app.schemas import RoomCreate, RoomResponse, RoomDetailResponse

router = APIRouter(prefix="/rooms", tags=["Rooms"])

@router.post("/", response_model=RoomResponse, status_code=status.HTTP_201_CREATED)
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

    if room.svg_element_id:
        existing_svg = db.query(Room).filter(
            Room.svg_element_id == room.svg_element_id,
            Room.floor_id == room.floor_id
        ).first()
        if existing_svg:
            raise HTTPException(
                status_code=400,
                detail="Cet identifiant SVG est déjà attribué à une autre salle de cet étage"
            )

    db_room = Room(**room.model_dump())
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room

@router.get("/floor/{floor_id}", response_model=List[RoomResponse])
def get_rooms_by_floor(floor_id: int, db: Session = Depends(get_db)):
    floor = db.query(Floor).filter(Floor.id == floor_id).first()
    if not floor:
        raise HTTPException(status_code=404, detail="Étage introuvable")
    return (
        db.query(Room)
        .filter(Room.floor_id == floor_id)
        .order_by(Room.name.asc())
        .all()
    )

@router.get("/{room_id}", response_model=RoomDetailResponse)
def get_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Salle introuvable")
    return room