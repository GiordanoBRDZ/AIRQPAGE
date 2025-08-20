from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    api_key: str = Field("DEV-CHANGE-ME", alias="API_KEY")
    db_url: str = Field("sqlite:///./data/airq.db", alias="DB_URL")

    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
