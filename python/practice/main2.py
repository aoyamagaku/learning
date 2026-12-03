class Repository:
    def get_products(self):
        return ["Laptop", "Mouse", "Monitor"]


class Service:
    def __init__(self):
        self.repository = Repository()

    def list_products(self):
        return self.repository.get_products()

products = Service()
print(products.list_products())