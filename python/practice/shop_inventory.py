class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock


class Customer:
    def __init__(self, name, money):
        self.name = name
        self.money = money


class Shop:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def find_product(self, name):
        for product in self.products:
            if product.name == name:
                return product
        return None

    def buy_product(self, customer, name, quantity):
        product = self.find_product(name)
        if product is not None:
            cost = product.price * quantity
            amount = product.stock
            if 0 < quantity <= amount and  customer.money >= cost:
                customer.money -= cost
                product.stock -= quantity
                return True
        return False

    def get_available_products(self):
        new_list = []
        for product in self.products:
            if product.stock > 0:
                new_list.append(product)
        return sorted(new_list, key=lambda product: product.price)

shop = Shop()

laptop = Product("Laptop", 50000, 3)
mouse = Product("Mouse", 2000, 5)
keyboard = Product("Keyboard", 4000, 0)

customer = Customer("Alex", 60000)

# Добавление товаров
shop.add_product(laptop)
shop.add_product(mouse)
shop.add_product(keyboard)

assert len(shop.products) == 3

# Поиск товара
assert shop.find_product("Laptop") is laptop
assert shop.find_product("Phone") is None

# Успешная покупка
assert shop.buy_product(customer, "Mouse", 2) is True
assert customer.money == 56000
assert mouse.stock == 3

# Несуществующий товар
assert shop.buy_product(customer, "Phone", 1) is False

# Недостаточно товара
assert shop.buy_product(customer, "Mouse", 10) is False

# Недостаточно денег
assert shop.buy_product(customer, "Laptop", 2) is False

# Некорректное количество
assert shop.buy_product(customer, "Mouse", 0) is False
assert shop.buy_product(customer, "Mouse", -1) is False

# Проверка состояния после неудачных покупок
assert customer.money == 56000
assert mouse.stock == 3
assert laptop.stock == 3

# Фильтрация и сортировка
assert shop.get_available_products() == [mouse, laptop]

print("Все тесты пройдены!")