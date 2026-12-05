from fastapi import APIRouter
from . import campus, building, floor, room, poi, course

api_router = APIRouter(prefix="/api")

api_router.include_router(campus.router)
api_router.include_router(building.router)
api_router.include_router(floor.router)
api_router.include_router(room.router)
api_router.include_router(poi.router)
api_router.include_router(course.router)