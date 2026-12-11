from datetime import datetime
from sqlalchemy.orm import Session
from typing import List, Optional
from app.models import Course

class CourseRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, course_id: int) -> Optional[Course]:
        return self.db.query(Course).filter(Course.id == course_id).first()

    def get_by_external_id(self, external_id: str) -> Optional[Course]:
        return self.db.query(Course).filter(Course.external_id == external_id).first()

    def get_by_room_id(self, room_id: int) -> List[Course]:
        return (
            self.db.query(Course)
            .filter(Course.room_id == room_id)
            .order_by(Course.start_time.asc())
            .all()
        )

    def get_overlapping_course(
        self, room_id: int, start_time: datetime, end_time: datetime
    ) -> Optional[Course]:
        return (
            self.db.query(Course)
            .filter(
                Course.room_id == room_id,
                Course.start_time < end_time,
                Course.end_time > start_time
            )
            .first()
        )

    def create(self, course: Course) -> Course:
        self.db.add(course)
        self.db.commit()
        self.db.refresh(course)
        return course