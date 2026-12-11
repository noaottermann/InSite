from fastapi import APIRouter
from . import buildings, campuses, courses, floors, points_of_interest, rooms

api_router = APIRouter(prefix="/api")

api_router.include_router(campuses.router)
api_router.include_router(buildings.router)
api_router.include_router(floors.router)
api_router.include_router(rooms.router)
api_router.include_router(points_of_interest.router)
api_router.include_router(courses.router)