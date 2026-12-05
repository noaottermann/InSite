from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from .core.database import get_db

app = FastAPI(
    title="API Insite",
    description="API pour l'application mobile InSite",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "API InSite opérationnelle"}

@app.get("/health")
def health(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT PostGIS_Version();")).scalar()
    return {"status": "ok", "postgis_version": result}