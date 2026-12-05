class Car:
    def __init__(self, name, price, is_rented = False):
        self.name = name
        self.price = price
        self.is_rented = is_rented

    def get_cost(self, days):
        return self.price * days

class Customer:
    def __init__(self, name, money):
        self.name = name
        self.money = money

    def rent_car(self, car, days):
        cost_car = car.get_cost(days)
        if not car.is_rented and self.money >= cost_car and days > 0:
            self.money -= cost_car
            car.is_rented = True
            return True
        return False


# 1. Успешная аренда
car = Car("BMW", 3000)
customer = Customer("Alex", 10000)

assert customer.rent_car(car, 3) is True
assert customer.money == 1000
assert car.is_rented is True

# 2. Недостаточно денег
car = Car("BMW", 3000)
customer = Customer("Alex", 5000)

assert customer.rent_car(car, 3) is False
assert customer.money == 5000
assert car.is_rented is False

# 3. Денег хватает ровно на аренду
car = Car("BMW", 3000)
customer = Customer("Alex", 3000)

assert customer.rent_car(car, 1) is True
assert customer.money == 0

# 4. Некорректное количество дней
car = Car("BMW", 3000)
customer = Customer("Alex", 10000)

assert customer.rent_car(car, -2) is False
assert customer.money == 10000
assert car.is_rented is False

# 5. Автомобиль уже арендован
car = Car("BMW", 3000, True)
customer = Customer("Alex", 10000)

assert customer.rent_car(car, 2) is False
assert customer.money == 10000

print("Все тесты пройдены!")
