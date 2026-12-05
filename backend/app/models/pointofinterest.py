from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from geoalchemy2 import Geometry
from ..core.database import Base

class PointOfInterest(Base):
    __tablename__ = "points_of_interest"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String)
    location = Column(Geometry(geometry_type="POINT", srid=4326))
    campus_id = Column(Integer, ForeignKey("campuses.id"), nullable=False)
    building_id = Column(Integer, ForeignKey("buildings.id"), nullable=True)

    campus = relationship("Campus", back_populates="points_of_interest")
    building = relationship("Building", back_populates="points_of_interest")

