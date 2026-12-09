from sqlalchemy import select
from sqlalchemy.orm import Session
from collections.abc import Sequence

from models.product import ProductORM


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> Sequence[ProductORM]:
        return self.db.scalars(select(ProductORM)).all()

    def get_by_id(self, product_id: str) -> ProductORM | None:
        return self.db.get(ProductORM, product_id)

    def create(self, title: str, price: int) -> ProductORM:
        new_product = ProductORM(title=title, price=price)
        self.db.add(new_product)
        return new_product