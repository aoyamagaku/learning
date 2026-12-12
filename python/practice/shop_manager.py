class Product:
    def __init__(self, id: int, name: str, price: float, quantity: int) -> None:
        self.id = id
        self.name = name
        self.price = price
        self.quantity = quantity

    def is_available(self) -> bool:
        if self.quantity > 0:
            return True
        return False

    def change_price(self, new_price: float) -> bool:
        if new_price > 0:
            self.price = new_price
            return True
        return False

    def add_quantity(self, quantity: int) -> bool:
        if quantity > 0:
            self.quantity += quantity
            return True
        return False

    def remove_quantity(self, quantity: int) -> bool:
        if 0 < quantity <= self.quantity:
            self.quantity -= quantity
            return True
        return False


class Shop:
    def __init__(self):
        self.products: list[Product] = []

    def find_product(self, product_id:int) -> Product | None:
        for product in self.products:
            if product_id == product.id:
                return product
        return None

    def add_product(self, new_product: Product) -> bool:
        product = self.find_product(new_product.id)
        if product is None:
            self.products.append(new_product)
            return True
        return False

    def change_product_price(self, product_id: int, new_price: float) -> bool:
        product = self.find_product(product_id)
        if product is not None:
            return product.change_price(new_price)
        return False

    def buy_product(self, product_id: int, quantity: int) -> bool:
        product = self.find_product(product_id)
        if product is not None:
            return product.remove_quantity(quantity)
        return False

    def get_available_products(self) -> list[Product]:
        available_products = []
        for product in self.products:
            if product.is_available():
                available_products.append(product)
        return available_products

    def get_total_quantity(self) -> int:
        total_quantity = 0
        for product in self.products:
            total_quantity += product.quantity
        return total_quantity

    def get_total_price(self) -> float:
        total_price = 0
        for product in self.products:
            total_price += product.price * product.quantity
        return total_price

    def add_product_quantity(self, product_id: int, quantity: int) -> bool:
        product = self.find_product(product_id)
        if product is not None:
            return product.add_quantity(quantity)
        return False




shop = Shop()

product1 = Product(1, "Phone", 800, 10)
product2 = Product(2, "Laptop", 1200, 5)
product3 = Product(3, "MacBook", 1200, 5)

shop.add_product(product1)
shop.add_product(product2)
shop.add_product(product3)

print(product1.quantity)
print(shop.buy_product(1,3))
print(product1.quantity)

print(product1.quantity)
print(shop.buy_product(1,10))
print(product1.quantity)

print(product1.quantity)
print(shop.buy_product(1,-1))
print(product1.quantity)

