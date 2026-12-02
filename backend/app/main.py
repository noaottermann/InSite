from fastapi import FastAPI

app = FastAPI(
    title="API Insite",
    description="API pour l'application mobile InSite",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "API InSite opérationnelle"}

@app.get("/health")
def health():
    return {"status": "ok"}