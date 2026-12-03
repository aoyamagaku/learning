from sqlalchemy.orm import Session

from repositories.task import TaskRepository
from schemas.task import ProductSchema, ProductCreate, ProductUpdate


class TaskService:
    def __init__(self, db: Session):
        self.db = db
        self.task_repository = TaskRepository(db=db)

    def list_tasks(self) -> list[ProductSchema]:
        products_orm = self.task_repository.get_all()
        return [ProductSchema(id=product.id, title=product.title, price=product.price, in_stock=product.in_stock)
                for product in products_orm]

    def create_task(self, product: ProductCreate) -> ProductSchema:
        self.task_repository.create(title=product.title, price=product.price)
        self.db.commit()

    def update_task(self, product: ProductUpdate) -> ProductSchema:
        pass