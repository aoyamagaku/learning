from sqlalchemy import select
from sqlalchemy.orm import Session
from collections.abc import Sequence

from models.task import ProductORM


class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> Sequence[ProductORM]:
        return self.db.scalars(select(ProductORM)).all()

    def get_by_id(self, task_id: str) -> ProductORM | None:
        return self.db.get(ProductORM, task_id)

    def create(self, title: str, price: int) -> ProductORM:
        new_product = ProductORM(title=title, price=price)
        self.db.add(new_product)
        self.db.commit()
        return new_product