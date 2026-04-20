from fastapi import FastAPI
from .routes import router

app = FastAPI(
    title="API de Estudiantes",
    description="API básica para gestionar estudiantes con CRUD",
    version="1.0.0"
)

app.include_router(router)