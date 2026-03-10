from pydantic import BaseModel

class ProductCreate(BaseModel):
    nombre: str
    precio_unitario: float
    cantidad_stock: int

class ProductResponse(ProductCreate):
    id: int

    class Config:
        from_attributes = True
