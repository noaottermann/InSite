from sqlalchemy.orm import Session
from typing import List, Optional
from app.models import Campus

class CampusRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> List[Campus]:
        return self.db.query(Campus).order_by(Campus.name.asc()).all()

    def get_by_id(self, campus_id: int) -> Optional[Campus]:
        return self.db.query(Campus).filter(Campus.id == campus_id).first()

    def get_by_name(self, name: str) -> Optional[Campus]:
        return self.db.query(Campus).filter(Campus.name == name).first()

    def create(self, campus: Campus) -> Campus:
        self.db.add(campus)
        self.db.commit()
        self.db.refresh(campus)
        return campus