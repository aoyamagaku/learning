from fastapi import HTTPException
from sqlalchemy.orm import Session

from main import update_products
from repositories.product import ProductRepository
from schemas.product import ProductSchema, ProductCreate, ProductUpdate


class ProductService:
    def __init__(self, db: Session):
        self.db = db
        self.product_repository = ProductRepository(db=db)

    def list_products(self) -> list[ProductSchema]:
        products_orm = self.product_repository.get_all()
        return [ProductSchema(id=product.id, title=product.title, price=product.price, in_stock=product.in_stock)
                for product in products_orm]

    def create_product(self, product: ProductCreate) -> ProductSchema:
        new_product = self.product_repository.create(title=product.title, price=product.price)

        self.db.commit()

        return ProductSchema(
            id=new_product.id,
            title=new_product.title,
            price=new_product.price,
            in_stock=new_product.in_stock
        )

    def update_product(self, product_id: str, product: ProductUpdate) -> ProductSchema:
        product_db = self.product_repository.get_by_id(product_id)

        if product_db is None:
            raise HTTPException(status_code=404)

        if product.title is not None:
            product_db.title = product.title
        if product.price is not None:
            product_db.price = product.price
        if product.in_stock is not None:
            product_db.in_stock = product.in_stock

        self.db.commit()

        return ProductSchema(
            id=product_db.id,
            title=product_db.title,
            price=product_db.price,
            in_stock=product_db.in_stock
        )