from sqlalchemy.orm import Session
from app.models.product_model import Product
from app.schemas.product_schema import ProductCreate

def create_product(db: Session, product: ProductCreate) -> Product:
    db_product = Product(
        nombre=product.nombre,
        precio_unitario=product.precio_unitario,
        cantidad_stock=product.cantidad_stock
    )
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

def get_all_products(db: Session) -> list[Product]:
    return db.query(Product).all()
