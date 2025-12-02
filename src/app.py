"""
API de Ventas de Productos
==========================
API REST construida con FastAPI para consultar ventas de productos.
Documentación automática disponible en /docs (Swagger UI) y /redoc.
"""

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date, timedelta
import pandas as pd
from prophet import Prophet
import logging

# Suprimir logs verbosos de Prophet
logging.getLogger('prophet').setLevel(logging.WARNING)
logging.getLogger('cmdstanpy').setLevel(logging.WARNING)

# ============================================================================
# Modelos Pydantic para documentación y validación
# ============================================================================

class HealthResponse(BaseModel):
    """Respuesta del endpoint de salud."""
    status: str = Field(..., example="healthy", description="Estado del servicio")
    timestamp: datetime = Field(..., description="Fecha y hora de la consulta")
    version: str = Field(..., example="1.0.0", description="Versión de la API")


class VentaItem(BaseModel):
    """Registro individual de venta."""
    ds: str = Field(..., example="2024-01-15", description="Fecha de la venta (formato YYYY-MM-DD)")
    y: float = Field(..., example=350.50, description="Monto de la venta")


class TrainRequest(BaseModel):
    """Request para entrenar el modelo Prophet."""
    ventas: List[VentaItem] = Field(..., description="Lista de ventas históricas")


class TrainResponse(BaseModel):
    """Respuesta del entrenamiento."""
    status: str = Field(..., example="success", description="Estado del entrenamiento")
    message: str = Field(..., description="Mensaje descriptivo")
    records_processed: int = Field(..., description="Número de registros procesados")
    date_range: dict = Field(..., description="Rango de fechas de los datos")


class PredictionItem(BaseModel):
    """Predicción individual."""
    ds: str = Field(..., description="Fecha de la predicción")
    yhat: float = Field(..., description="Valor predicho")
    yhat_lower: float = Field(..., description="Límite inferior del intervalo de confianza")
    yhat_upper: float = Field(..., description="Límite superior del intervalo de confianza")


class PredictResponse(BaseModel):
    """Respuesta de predicción."""
    status: str = Field(..., example="success", description="Estado de la predicción")
    predictions: List[PredictionItem] = Field(..., description="Lista de predicciones")
    periods: int = Field(..., description="Número de períodos predichos")

# ============================================================================
# Configuración de FastAPI
# ============================================================================

app = FastAPI(
    title="API de Ventas de Productos",
    description="""
## API para gestión y consulta de ventas de productos

Esta API permite:
* **Verificar el estado del servicio** - Endpoint de health check
* **Consultar ventas de productos** - Con filtros opcionales por producto y fecha
* **Predecir demanda** - Usar Prophet de Meta para predicción a 30 días

### Autenticación
Actualmente la API no requiere autenticación.

### Contacto
Para soporte técnico, contactar al equipo de desarrollo.
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_tags=[
        {"name": "Health", "description": "Endpoints de monitoreo y salud del servicio"},
        {"name": "Ventas", "description": "Endpoints para consultar ventas de productos"},
        {"name": "Predicción", "description": "Endpoints de predicción de demanda con Prophet"},
    ]
)

# ============================================================================
# Endpoints
# ============================================================================

@app.get(
    "/health",
    response_model=HealthResponse,
    tags=["Health"],
    summary="Verificar estado del servicio",
    description="Retorna el estado actual del servicio, útil para monitoreo y health checks.",
    responses={
        200: {"description": "Servicio funcionando correctamente"}
    }
)
async def health_check():
    """
    Endpoint de health check para verificar que el servicio está activo.
    
    Retorna:
    - **status**: Estado del servicio (healthy/unhealthy)
    - **timestamp**: Fecha y hora de la consulta
    - **version**: Versión actual de la API
    """
    return HealthResponse(
        status="healthy",
        timestamp=datetime.now(),
        version="1.0.0"
    )


# Variable global para almacenar el modelo entrenado
trained_model: Optional[Prophet] = None


@app.post(
    "/train",
    response_model=TrainResponse,
    tags=["Predicción"],
    summary="Entrenar modelo Prophet con datos de ventas",
    description="Recibe datos históricos de ventas y entrena un modelo Prophet para predicción de demanda.",
    responses={
        200: {"description": "Modelo entrenado exitosamente"},
        400: {"description": "Datos de entrada inválidos"},
        500: {"description": "Error durante el entrenamiento"}
    }
)
async def train_model(request: TrainRequest):
    """
    Entrena el modelo Prophet con los datos de ventas proporcionados.
    
    Los datos deben incluir:
    - **ds**: Fecha en formato YYYY-MM-DD
    - **y**: Valor numérico de la venta
    
    El modelo se almacena en memoria para ser usado por el endpoint /predict.
    """
    global trained_model
    
    try:
        # Validar que hay datos
        print(request.ventas)
        if not request.ventas or len(request.ventas) < 2:
            raise HTTPException(
                status_code=400,
                detail="Se requieren al menos 2 registros de ventas para entrenar el modelo"
            )
        
        # Convertir a DataFrame
        data = [{"ds": v.ds, "y": v.y} for v in request.ventas]
        df = pd.DataFrame(data)
        df["ds"] = pd.to_datetime(df["ds"])
        
        # Agregar ventas por fecha (sumar si hay múltiples ventas en el mismo día)
        df = df.groupby("ds", as_index=False)["y"].sum()
        df = df.sort_values("ds").reset_index(drop=True)
        
        # Entrenar Prophet
        model = Prophet(
            yearly_seasonality=True,
            weekly_seasonality=True,
            daily_seasonality=False
        )
        model.fit(df)
        
        # Guardar modelo entrenado
        trained_model = model
        
        return TrainResponse(
            status="success",
            message="Modelo Prophet entrenado exitosamente",
            records_processed=len(df),
            date_range={
                "start": df["ds"].min().strftime("%Y-%m-%d"),
                "end": df["ds"].max().strftime("%Y-%m-%d")
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error durante el entrenamiento: {str(e)}"
        )


@app.get(
    "/predict",
    response_model=PredictResponse,
    tags=["Predicción"],
    summary="Generar predicciones de demanda",
    description="Genera predicciones de demanda usando el modelo Prophet entrenado.",
    responses={
        200: {"description": "Predicciones generadas exitosamente"},
        400: {"description": "Modelo no entrenado"},
        500: {"description": "Error durante la predicción"}
    }
)
async def predict(
    periods: int = Query(
        default=30,
        ge=1,
        le=365,
        description="Número de días a predecir (1-365)"
    )
):
    """
    Genera predicciones de demanda para los próximos N días.
    
    Requiere que el modelo haya sido entrenado previamente con /train.
    
    Parámetros:
    - **periods**: Número de días a predecir (default: 30)
    
    Retorna predicciones con intervalos de confianza.
    """
    global trained_model
    
    if trained_model is None:
        raise HTTPException(
            status_code=400,
            detail="No hay modelo entrenado. Primero entrena el modelo usando POST /train"
        )
    
    try:
        # Generar fechas futuras
        future = trained_model.make_future_dataframe(periods=periods)
        
        # Hacer predicciones
        forecast = trained_model.predict(future)
        
        # Tomar solo las predicciones futuras
        forecast = forecast.tail(periods)
        
        predictions = [
            PredictionItem(
                ds=row["ds"].strftime("%Y-%m-%d"),
                yhat=round(row["yhat"], 2),
                yhat_lower=round(row["yhat_lower"], 2),
                yhat_upper=round(row["yhat_upper"], 2)
            )
            for _, row in forecast.iterrows()
        ]
        
        return PredictResponse(
            status="success",
            predictions=predictions,
            periods=periods
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error durante la predicción: {str(e)}"
        )


# ============================================================================
# Punto de entrada
# ============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
