from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from app.routers import api_router
from sqlalchemy.orm import Session
from sqlalchemy import text
from .core.database import get_db

app = FastAPI(
    title="API Insite",
    description="API pour l'application mobile InSite",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)

@app.get("/")
def root():
    return {"status": "API InSite opérationnelle"}

@app.get("/")
def home():
    return {"message": "API InSite opérationnelle"}

@app.get("/health")
def health(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT PostGIS_Version();")).scalar()
    return {"status": "ok", "postgis_version": result}