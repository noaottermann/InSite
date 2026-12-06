from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models import Course, Room
from app.schemas import CourseCreate, CourseResponse

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(course: CourseCreate, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == course.room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Salle introuvable")

    overlapping_course = db.query(Course).filter(
        Course.room_id == course.room_id,
        Course.start_time < course.end_time,
        Course.end_time > course.start_time
    ).first()
    if overlapping_course:
        raise HTTPException(
            status_code=400,
            detail=f"Conflit d'horaire : la salle est déjà occupée par le cours '{overlapping_course.title}' sur ce créneau."
        )

    db_course = Course(**course.model_dump())
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

@router.get("/room/{room_id}", response_model=List[CourseResponse])
def get_courses_by_room(room_id: int, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Salle introuvable")
    return db.query(Course).filter(Course.room_id == room_id).order_by(Course.start_time).all()