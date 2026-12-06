from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from geoalchemy2 import Geometry
from ..core.database import Base

class Campus(Base):
    __tablename__ = "campuses"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    city = Column(String, nullable=False)
    center = Column(Geometry(geometry_type="POINT", srid=4326), nullable=False)
    
    buildings = relationship("Building", back_populates="campus", cascade="all, delete-orphan")
    points_of_interest = relationship("PointOfInterest", back_populates="campus")
