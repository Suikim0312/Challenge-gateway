from typing import Optional
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Challenge Gateway"
    API_V1_STR: str = "/api/v1"
    
    POSTGRES_SERVER: str = "localhost"
    POSTGRES_USER: str = "postgres"
    POSTGRES_PASSWORD: str = "password"
    POSTGRES_DB: str = "challenge_gateway"
    POSTGRES_PORT: str = "5432"
    
    SECRET_KEY: str = "supersecretkey_please_change_in_production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440
    
    SQLITE_DB: str = "sqlite+aiosqlite:///./challenge_gateway.db"
    
    @property
    def async_database_url(self) -> str:
        return self.SQLITE_DB
        
    class Config:
        env_file = ".env"

settings = Settings()
