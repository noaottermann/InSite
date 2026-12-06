from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from ..core.database import Base

class Floor(Base):
    __tablename__ = "floors"
    id = Column(Integer, primary_key=True, index=True)
    level = Column(Integer, nullable=False)  # ex: 0 pour RDC, 1 pour 1er étage
    name = Column(String)                    # ex: "Rez-de-chaussée"
    svg_plan_url = Column(String)            # Lien ou chemin vers le plan SVG intérieur
    building_id = Column(Integer, ForeignKey("buildings.id"))
    
    building = relationship("Building", back_populates="floors")
    rooms = relationship("Room", back_populates="floor")

    __table_args__ = (
        UniqueConstraint("level", "building_id", name="uq_floor_level_building"),
    )