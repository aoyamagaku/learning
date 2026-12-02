from contextlib import asynccontextmanager
from uuid import uuid4


from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker, Session, DeclarativeBase, Mapped, mapped_column
from starlette import status

DATABASE_URL = "postgresql+psycopg://postgres:admin@127.0.0.1:15433/practice"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker[Session](bind=engine)


class Base(DeclarativeBase):
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda: str(uuid4()))



class ProductORM(Base):
    __tablename__ = "products"
    title: Mapped[str]
    price: Mapped[int]
    in_stock: Mapped[bool] = mapped_column(default=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


app = FastAPI(lifespan=lifespan)


class ProductSchema(BaseModel):
    id: str
    title: str
    price: int
    in_stock: bool


class ProductCreate(BaseModel):
    title: str
    price: int


class ProductUpdate(BaseModel):
    title: str | None = None
    price: int | None = None
    in_stock: bool | None = None


def product_orm_to_model(product: ProductORM) -> ProductSchema:
    return ProductSchema(id=product.id, title=product.title, price=product.price, in_stock=product.in_stock)

@app.get("/products")
def show_products(db: Session = Depends(get_db)) -> list[ProductSchema]:
    products = db.scalars(select(ProductORM)).all()
    production = []
    for product in products:
        production.append(product_orm_to_model(product))
    return production


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    new_product = ProductORM(title=product.title, price=product.price)
    db.add(new_product)
    db.commit()
    return product_orm_to_model(new_product)

@app.patch("/products/{product_id}")
def update_products(product_id: str,product: ProductUpdate, db: Session = Depends(get_db)):
    product_db = db.get(ProductORM, product_id)
    if product_db is None:
        raise HTTPException(status_code=404)

    if product.title is not None:
        product_db.title = product.title

    if product.price is not None:
        product_db.price = product.price

    if product.in_stock is not None:
        product_db.in_stock = product.in_stock

    db.commit()
    return product_orm_to_model(product_db)