from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from geoalchemy2 import Geometry
from ..core.database import Base

class Building(Base):
    __tablename__ = "buildings"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    code = Column(String, unique=True)
    campus_id = Column(Integer, ForeignKey("campuses.id"))
    geometry = Column(Geometry(geometry_type="POLYGON", srid=4326))
    
    campus = relationship("Campus", back_populates="buildings")
    floors = relationship("Floor", back_populates="building")
    points_of_interest = relationship("PointOfInterest", back_populates="building")