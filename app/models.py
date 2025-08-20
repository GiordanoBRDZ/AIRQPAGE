from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class Reading(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    node_id: str
    
    # Sensores ambientales básicos
    temperature: Optional[float] = Field(default=None, alias="t")
    humidity: Optional[float] = Field(default=None, alias="rh") 
    co2: Optional[float] = None
    
    # Gases tóxicos
    co: Optional[float] = None      # Monóxido de carbono
    h2s: Optional[float] = None     # Sulfuro de hidrógeno
    nh3: Optional[float] = None     # Amoníaco
    
    # Geolocalización
    lat: Optional[float] = None     # Latitud
    lon: Optional[float] = None     # Longitud
    
    # Nivel de alerta (0=OK, 1=Warning, 2=Danger)
    alert_level: Optional[int] = None
    
    # Metadatos
    timestamp: datetime = Field(default_factory=datetime.utcnow)
