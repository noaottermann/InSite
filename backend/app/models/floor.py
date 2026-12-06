from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from ..core.database import Base

class Floor(Base):
    __tablename__ = "floors"
    id = Column(Integer, primary_key=True, index=True)
    level = Column(Integer, nullable=False)
    name = Column(String, nullable=True)
    svg_plan_url = Column(String, nullable=True)
    building_id = Column(Integer, ForeignKey("buildings.id"), nullable=False, index=True)
    
    building = relationship("Building", back_populates="floors")
    rooms = relationship("Room", back_populates="floor", cascade="all, delete-orphan")

    __table_args__ = (
        UniqueConstraint("level", "building_id", name="uq_floor_level_building"),
    )
