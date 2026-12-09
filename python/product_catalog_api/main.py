from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import  select
from sqlalchemy.orm import Session
from starlette import status

from models.base import Base
from models.product import ProductORM
from db.session import engine
from schemas.product import ProductSchema, ProductCreate, ProductUpdate
from db.session import get_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(lifespan=lifespan)


def product_orm_to_model(product: ProductORM) -> ProductSchema:
    return ProductSchema(id=product.id, title=product.title,
                         price=product.price, in_stock=product.in_stock)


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