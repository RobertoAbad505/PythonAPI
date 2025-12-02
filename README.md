# 🐍 PythonAPI: Servicio de Inferencias de IA

## 🎯 Objetivo del Proyecto

Este proyecto es una API RESTful construida con **FastAPI** cuyo objetivo principal es servir (hostear) modelos de Machine Learning.

La arquitectura está diseñada bajo el patrón de **Separación de Preocupaciones** para facilitar la escalabilidad, el versionamiento (MLOps) y la integración continua (CI/CD).

Desarrollado como parte del plan de crecimiento profesional en Python y **Mobile AI Integrations**.

## 🚀 Tecnologías Clave

* **Lenguaje:** Python 3.11+ (Recomendado)
* **Framework API:** FastAPI (Alto rendimiento, Asíncrono)
* **Servidor:** Uvicorn (ASGI)
* **Ingeniería de Datos:** NumPy, Pandas
* **Machine Learning (Fases Posteriores):** PyTorch, Hugging Face, Core ML Tools

## 🏗️ Estructura Modular

El proyecto sigue una estructura modular para mantener la lógica separada:

* `main.py`: Punto de entrada del servidor.
* `api/`: Rutas y *endpoints* web.
* `core/`: Configuración centralizada, variables de entorno.
* `services/`: Contiene la lógica de negocio y la lógica del modelo de IA.

## ⚙️ Configuración y Ejecución Local

### 1. Requisitos

* Python 3.11 o superior.
* Git.

### 2. Configuración del Entorno Virtual

```bash
# Crear el entorno virtual
python3 -m venv venv_ia
# Activar el entorno
source venv_ia/bin/activate
# (En Windows, usar: .\venv_ia\Scripts\activate)