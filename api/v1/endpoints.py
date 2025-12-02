# api/v1/endpoints.py
from fastapi import APIRouter
from core.models import DatosDeEntrada, ResultadoPrediccion
from services.ai_service import simular_prediccion_ia

#inicializar el router
router = APIRouter()

#EL endpoint ahora usa los modelos de Pydantic para Input y output
@router.post("/predecir/", response_model=ResultadoPrediccion)
def predecir(datos: DatosDeEntrada):

    #1. LLAMAR AL SERVICIO QUE CONTIENE LA LOGICA DE IA
    prediccion_str = simular_prediccion_ia(datos)

    #2. construir y retornar el resultado, asegurando que cumpla con el modelo del contrato ResultadoPrediccion
    return { 
        "prediccion": prediccion_str,
        "longitud_caracteres": len(datos.texto)
    }