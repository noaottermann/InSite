from .course import CourseBase, CourseCreate, CourseResponse
from .room import RoomBase, RoomCreate, RoomResponse
from .floor import FloorBase, FloorCreate, FloorResponse
from .building import BuildingBase, BuildingCreate, BuildingResponse
from .campus import CampusBase, CampusCreate, CampusResponse
from .poi import PointOfInterestBase, PointOfInterestCreate, PointOfInterestResponse

__all__ = [
    "CourseBase", "CourseCreate", "CourseResponse",
    "RoomBase", "RoomCreate", "RoomResponse",
    "FloorBase", "FloorCreate", "FloorResponse",
    "BuildingBase", "BuildingCreate", "BuildingResponse",
    "CampusBase", "CampusCreate", "CampusResponse",
    "PointOfInterestBase", "PointOfInterestCreate", "PointOfInterestResponse",
]