from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from ..core.database import Base

class Room(Base):
    __tablename__ = "rooms"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)    # ex: "Amphi A", "Salle E204"
    room_type = Column(String)               # ex: "amphitheatre", "td", "bureau"
    svg_element_id = Column(String)          # ID de la forme dans le fichier SVG
    floor_id = Column(Integer, ForeignKey("floors.id"))
    
    floor = relationship("Floor", back_populates="rooms")
    courses = relationship("Course", back_populates="room")

    __table_args__ = (
        UniqueConstraint("name", "floor_id", name="uq_room_name_floor"),
    )