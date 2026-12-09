class Phone:
    def __init__(self, name, battery):
        self.name = name
        self.battery = battery

    def __str__(self):
        return f"Name: {self.name}, Battery: {self.battery}"

    def charge(self, amount):
        if amount <= 0:
            raise ValueError("Неверное значение")
        self.battery += amount
        if self.battery > 100:
            self.battery = 100

    def use(self, amount):
        if amount <= 0:
            raise ValueError("Неверное значение")
        self.battery -= amount
        if self.battery < 0:
            self.battery = 0

    def is_charged(self):
        return self.battery == 100

    def share_charge(self, other, amount):
        if self.battery >= amount and other.battery + amount <= 100:
            self.use(amount)
            other.charge(amount)

# 1. Успешная передача
p1 = Phone("Pixel", 80)
p2 = Phone("iPhone", 40)
p1.share_charge(p2, 30)
assert p1.battery == 50 and p2.battery == 70

# 2. Недостаточно заряда
p1 = Phone("Pixel", 20)
p2 = Phone("iPhone", 40)
p1.share_charge(p2, 30)
assert p1.battery == 20 and p2.battery == 40

# 3. Превышение лимита второго телефона
p1 = Phone("Pixel", 80)
p2 = Phone("iPhone", 90)
p1.share_charge(p2, 30)
assert p1.battery == 80 and p2.battery == 90

# 4. Передача всего заряда
p1 = Phone("Pixel", 50)
p2 = Phone("iPhone", 50)
p1.share_charge(p2, 50)
assert p1.battery == 0 and p2.battery == 100

# 5. Передача полностью заряженному телефону
p1 = Phone("Pixel", 80)
p2 = Phone("iPhone", 100)
p1.share_charge(p2, 10)
assert p1.battery == 80 and p2.battery == 100

# 6. Передача телефону с большим зарядом
p1 = Phone("Pixel", 30)
p2 = Phone("iPhone", 60)
p1.share_charge(p2, 20)
assert p1.battery == 10 and p2.battery == 80

# 7. Недостаточно заряда для передачи
p1 = Phone("Pixel", 20)
p2 = Phone("iPhone", 10)
p1.share_charge(p2, 30)
assert p1.battery == 20 and p2.battery == 10

print("Все тесты пройдены!")