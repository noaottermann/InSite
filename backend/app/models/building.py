from sqlalchemy import Column, Integer, String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from geoalchemy2 import Geometry
from ..core.database import Base

class Building(Base):
    __tablename__ = "buildings"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    code = Column(String, nullable=False)
    campus_id = Column(Integer, ForeignKey("campuses.id"), nullable=False)
    geometry = Column(Geometry(geometry_type="POLYGON", srid=4326), nullable=False)
    
    campus = relationship("Campus", back_populates="buildings")
    floors = relationship("Floor", back_populates="building", cascade="all, delete-orphan")
    points_of_interest = relationship("PointOfInterest", back_populates="building")

    __table_args__ = (
        UniqueConstraint("name", "campus_id", name="uq_building_name_campus"),
        UniqueConstraint("code", "campus_id", name="uq_building_code_campus"),
    )
