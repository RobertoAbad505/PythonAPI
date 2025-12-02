# core/models.py
from pydantic import BaseModel

# Esquema de datos de entrada (lo que la app de iOS enviará)
class DatosDeEntrada(BaseModel):
    texto: str
    temperatura: float = 0.5  # Valor por defecto

# Esquema de datos de salida (lo que la API responderá)
class ResultadoPrediccion(BaseModel):
    prediccion: str
    longitud_caracteres: int