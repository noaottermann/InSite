from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models import Course, Room
from app.schemas import CourseCreate, CourseResponse

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.post("/", response_model=CourseResponse)
def create_course(course: CourseCreate, db: Session = Depends(get_db)):
    room = db.query(Room).filter(Room.id == course.room_id).first()
    if not room:
        raise HTTPException(status_code=404, detail="Salle introuvable")

    db_course = Course(**course.model_dump())
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

@router.get("/room/{room_id}", response_model=List[CourseResponse])
def get_courses_by_room(room_id: int, db: Session = Depends(get_db)):
    return db.query(Course).filter(Course.room_id == room_id).all()
