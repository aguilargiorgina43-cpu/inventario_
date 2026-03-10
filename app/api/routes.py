from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.product_schema import ProductCreate, ProductResponse
from app.services import product_service

router = APIRouter(prefix="/productos", tags=["Productos"])

@router.post("/", response_model=ProductResponse, summary="Registrar nuevo producto")
def crear_producto(product: ProductCreate, db: Session = Depends(get_db)):
    return product_service.agregar_producto(db, product)

@router.get("/", response_model=list[ProductResponse], summary="Listar todos los productos")
def obtener_productos(db: Session = Depends(get_db)):
    return product_service.listar_productos(db)
