from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.core.config import settings
from app.core.database import init_db
from app.api.routes import payments, webhooks

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Al iniciar la app, creamos las tablas en la BD
    await init_db()
    yield
    # Lógica de apagado si es necesaria

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="API de Pasarela de Pagos con soporte de idempotencia y webhook simulado.",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(payments.router, prefix="/payments", tags=["Payments"])
app.include_router(webhooks.router, prefix="/webhooks", tags=["Webhooks"])

@app.get("/")
async def root():
    return {"message": "Bienvenido a la API de Pasarela de Pagos. Visita /docs para la documentación."}
