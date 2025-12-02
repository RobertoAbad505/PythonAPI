# core/config.py
from pydantic_settings import BaseSettings # Importa BaseSettings de pydantic_settings

class Settings(BaseSettings):
    # Configuración del servidor
    API_V1_STR: str = "/api/v1"
    SERVER_HOST: str = "0.0.0.0"
    SERVER_PORT: int = 8000
    
    # Configuración de ML (Se usará en fases futuras)
    MODEL_PATH: str = "./services/modelo_simulado.pkl"
    
    class Config:
        env_file = ".env"

settings = Settings()