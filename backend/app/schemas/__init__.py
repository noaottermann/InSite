from .course import CourseBase, CourseCreate, CourseResponse
from .room import RoomBase, RoomCreate, RoomResponse, RoomDetailResponse, RoomType
from .floor import FloorBase, FloorCreate, FloorResponse, FloorDetailResponse
from .building import BuildingBase, BuildingCreate, BuildingResponse
from .campus import CampusBase, CampusCreate, CampusResponse, CampusDetailResponse
from .point_of_interest import PointOfInterestBase, PointOfInterestCreate, PointOfInterestResponse, PointOfInterestCategory

__all__ = [
    "CourseBase", "CourseCreate", "CourseResponse",
    "RoomBase", "RoomCreate", "RoomResponse", "RoomDetailResponse", "RoomType",
    "FloorBase", "FloorCreate", "FloorResponse", "FloorDetailResponse",
    "BuildingBase", "BuildingCreate", "BuildingResponse",
    "CampusBase", "CampusCreate", "CampusResponse", "CampusDetailResponse",
    "PointOfInterestBase", "PointOfInterestCreate", "PointOfInterestResponse", "PointOfInterestCategory"
]
