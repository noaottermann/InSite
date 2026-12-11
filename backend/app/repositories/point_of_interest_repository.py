from sqlalchemy.orm import Session
from typing import List, Optional
from app.models import PointOfInterest


class PointOfInterestRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(
        self,
        campus_id: Optional[int] = None,
        category: Optional[str] = None,
    ) -> List[PointOfInterest]:
        query = self.db.query(PointOfInterest)
        if campus_id is not None:
            query = query.filter(PointOfInterest.campus_id == campus_id)
        if category is not None:
            query = query.filter(PointOfInterest.category == category)
        return query.order_by(PointOfInterest.name.asc()).all()

    def get_by_id(self, poi_id: int) -> Optional[PointOfInterest]:
        return (
            self.db.query(PointOfInterest)
            .filter(PointOfInterest.id == poi_id)
            .first()
        )

    def create(self, poi: PointOfInterest) -> PointOfInterest:
        self.db.add(poi)
        self.db.commit()
        self.db.refresh(poi)
        return poi