from pydantic import BaseModel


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