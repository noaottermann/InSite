from sqlalchemy import Column, Integer, String
from geoalchemy2 import Geometry
from .database import Base

class Batiment(Base):
    __tablename__ = "batiments"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, nullable=False)
    geometrie = Column(Geometry(geometry_type="POLYGON", srid=4326))
