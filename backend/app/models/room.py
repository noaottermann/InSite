from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint, JSON
from sqlalchemy.orm import relationship
from ..core.database import Base

class Room(Base):
    __tablename__ = "rooms"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    room_type = Column(String, nullable=False, index=True)
    capacity = Column(Integer, nullable=True)
    equipments = Column(JSON, nullable=False, default=list)
    svg_element_id = Column(String, nullable=True)
    floor_id = Column(Integer, ForeignKey("floors.id"), nullable=False, index=True)
    
    floor = relationship("Floor", back_populates="rooms")
    courses = relationship("Course", back_populates="room", cascade="all, delete-orphan")

    __table_args__ = (
        UniqueConstraint("name", "floor_id", name="uq_room_name_floor"),
        UniqueConstraint("svg_element_id", "floor_id", name="uq_room_svg_floor"),
    )