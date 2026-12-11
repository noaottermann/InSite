from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas import CourseCreate, CourseResponse
from app.services.course_service import CourseService

router = APIRouter(prefix="/courses", tags=["Courses"])

def get_course_service(db: Session = Depends(get_db)) -> CourseService:
    return CourseService(db)

@router.post("/", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(
    course: CourseCreate,
    service: CourseService = Depends(get_course_service)
):
    return service.create_course(course)

@router.get("/room/{room_id}", response_model=List[CourseResponse])
def get_courses_by_room(
    room_id: int,
    service: CourseService = Depends(get_course_service)
):
    return service.get_courses_by_room(room_id)