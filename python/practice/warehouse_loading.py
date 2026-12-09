class Warehouse:
    def __init__(self, name, items):
        self.name = name
        self.items = items

    def add_items(self, amount):
        if amount < 0:
            raise ValueError('Укажите верное значение')
        self.items += amount

    def remove_items(self, amount):
        if 0 < amount <= self.items:
            self.items -= amount
            return True
        return False


class Truck:
    def __init__(self, name, capacity, cargo = 0):
        self.name = name
        self.capacity = capacity
        self.cargo = cargo

    def load(self, warehouse, amount):
        truck_cap = self.capacity - self.cargo

        if 0 < amount <= truck_cap:
            if warehouse.remove_items(amount):
                self.cargo += amount
                return True
        return False

    def unload(self, warehouse):
        warehouse.add_items(self.cargo)
        self.cargo = 0

warehouse1 = Warehouse("London", 100)
warehouse2 = Warehouse("Berlin", 20)
truck = Truck("Volvo", 50)

print(truck.load(warehouse1, 30))
print(truck.load(warehouse1, 25))

print(warehouse1.items)
print(truck.cargo)

truck.unload(warehouse2)

print(warehouse2.items)
print(truck.cargo)