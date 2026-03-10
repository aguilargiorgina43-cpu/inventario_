from sqlalchemy.orm import Session
from app.repositories import product_repo
from app.schemas.product_schema import ProductCreate, ProductResponse

def agregar_producto(db: Session, product: ProductCreate) -> ProductResponse:
    return product_repo.create_product(db, product)

def listar_productos(db: Session) -> list[ProductResponse]:
    return product_repo.get_all_products(db)
