from fastapi import FastAPI
from app.core.config import settings
from app.core.database import Base, engine
from app.models import user, campaign

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name)

@app.get("/")
def root():
    return {"message": f"{settings.app_name} API is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}