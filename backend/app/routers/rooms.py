from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas import RoomCreate, RoomResponse, RoomDetailResponse
from app.services.room_service import RoomService

router = APIRouter(prefix="/rooms", tags=["Rooms"])

def get_room_service(db: Session = Depends(get_db)) -> RoomService:
    return RoomService(db)

@router.post("/", response_model=RoomResponse, status_code=status.HTTP_201_CREATED)
def create_room(
    room: RoomCreate,
    service: RoomService = Depends(get_room_service)
):
    return service.create_room(room)

@router.get("/floor/{floor_id}", response_model=List[RoomResponse])
def get_rooms_by_floor(
    floor_id: int,
    service: RoomService = Depends(get_room_service)
):
    return service.get_rooms_by_floor(floor_id)

@router.get("/{room_id}", response_model=RoomDetailResponse)
def get_room(
    room_id: int,
    service: RoomService = Depends(get_room_service)
):
    return service.get_room_by_id(room_id)