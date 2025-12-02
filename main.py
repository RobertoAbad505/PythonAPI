# main.py
from fastapi import FastAPI
from api.v1.endpoints import router as api_v1_router
from core.config import settings

# Inicializar la aplicación con título y descripción
app = FastAPI(
    title="Servicio de Inferencias IA by RobertSoft",
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Incluir las rutas de la versión 1 de la API
# Todas las rutas dentro de endpoints.py serán accesibles bajo el prefijo /api/v1
app.include_router(api_v1_router, prefix=settings.API_V1_STR)

# El servidor se ejecuta con uvicorn main:app --reload