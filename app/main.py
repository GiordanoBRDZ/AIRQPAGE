from fastapi import FastAPI, Depends, Header, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from typing import Optional, List
from sqlmodel import Session, select
from .database import init_db, get_session
from .models import Reading
from .config import settings

app = FastAPI(title="AirQ Platform API", version="1.0.0")

# Configurar CORS para permitir requests del frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir archivos estáticos (dashboard web)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.on_event("startup")
def on_startup():
    init_db()

def check_api_key(x_api_key: Optional[str] = Header(None, alias="X-API-Key")) -> None:
    print(f"Received API Key: {x_api_key}")  # Debug temporal
    print(f"Expected API Key: {settings.api_key}")  # Debug temporal
    if not x_api_key or x_api_key != settings.api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API Key"
        )


@app.get("/")
def read_root():
    return {
        "message": "AirQ Platform API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "ingest": "POST /ingest",
            "readings": "GET /readings", 
            "debug": "GET /debug",
            "dashboard": "/static/dashboard.html"
        }
    }

@app.post("/ingest", response_model=Reading)
def ingest_reading(
    payload: Reading,
    session: Session = Depends(get_session),
    api_key_check: None = Depends(check_api_key)
):
    session.add(payload)
    session.commit()
    session.refresh(payload)
    return payload

@app.get("/readings", response_model=List[Reading])
def list_readings(
    session: Session = Depends(get_session),
    api_key_check: None = Depends(check_api_key)
):
    results = session.exec(select(Reading)).all()
    return results

@app.get("/debug")
def debug():
    return {
        "message": "AirQ Platform Debug Info",
        "API_KEY": "***" if settings.api_key else "No configurada",
        "DB_URL": settings.db_url,
        "DB_status": "OK",
        "environment": "production"
    }
