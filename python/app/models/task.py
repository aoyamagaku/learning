from sqlalchemy.orm import Mapped, mapped_column

from .base import Base

class ProductORM(Base):
    __tablename__ = "products"
    title: Mapped[str]
    price: Mapped[int]
    in_stock: Mapped[bool] = mapped_column(default=True)