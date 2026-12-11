from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.models import Course
from app.schemas import CourseCreate
from app.repositories.course_repository import CourseRepository
from app.repositories.room_repository import RoomRepository

class CourseService:
    def __init__(self, db: Session):
        self.course_repo = CourseRepository(db)
        self.room_repo = RoomRepository(db)

    def get_courses_by_room(self, room_id: int) -> List[Course]:
        # Vérifier d'abord que la salle existe
        room = self.room_repo.get_by_id(room_id)
        if not room:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Salle introuvable"
            )
        return self.course_repo.get_by_room_id(room_id)

    def create_course(self, course_data: CourseCreate) -> Course:
        room = self.room_repo.get_by_id(course_data.room_id)
        if not room:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Salle introuvable"
            )

        if course_data.external_id:
            if self.course_repo.get_by_external_id(course_data.external_id):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Un cours avec cet identifiant externe existe déjà"
                )

        overlapping = self.course_repo.get_overlapping_course(
            room_id=course_data.room_id,
            start_time=course_data.start_time,
            end_time=course_data.end_time
        )
        if overlapping:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Conflit d'horaire : la salle est déjà occupée par le cours '{overlapping.title}' sur ce créneau."
            )

        new_course = Course(**course_data.model_dump())
        return self.course_repo.create(new_course)