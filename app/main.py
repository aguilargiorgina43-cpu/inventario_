from fastapi import FastAPI
from app.api.routes import router
from app.core.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Gestión de Inventario",
    description="API para registrar productos con nombre, precio unitario y cantidad en stock",
    version="1.0.0"
)

app.include_router(router)
