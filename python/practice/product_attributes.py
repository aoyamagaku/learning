# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#
#     def work(self):
#         return f"{self.name} работает просто так"
#
#     def __str__(self):
#         return f"{self.name} работает за ЗП {self.salary}"
#
#
# class Developer(Employee):
#     def __init__(self, name, salary, language):
#         super().__init__(name, salary)
#         self.language = language
#
#     def work(self):
#         return f"{self.name} работает в PyCharm/GoLand"
#
#     def __str__(self):
#         return f"{self.name} работает на {self.language}. ЗП: {self.salary}"
#
#
# class Designer(Employee):
#     def __init__(self, name, salary, tool):
#         super().__init__(name, salary)
#         self.tool = tool
#
#     def work(self):
#         return f"{self.name} работает в Figma"
#
#     def __str__(self):
#         return f"{self.name} работает в {self.tool}. ЗП: {self.salary}"
#
#
# employees = [
#     Developer("Max", 100000, "Python"),
#     Designer("Alex", 80000, "Figma"),
#     Developer("John", 120000, "Go")
# ]
#
#
# for employee in employees:
#     print(employee)
#     print(employee.work())
#     print(employee.__dict__)

class Product:
    def __init__(self, title, price, category):
        self.title = title
        self.price = price
        self.category = category

    def __str__(self):
        return f"{self.title} | {self.price} | {self.category}"


    def update_attribute(self, title, new_title):
        if title in self.__dict__:
            self.__dict__[title] = new_title
            return new_title
        else:
            raise AttributeError(f"Атрибута {title} не существует")

    def show_attributes(self):
        print(self.__dict__)




product = Product("iPhone", 50000, "Electronics")
print(product)
product.update_attribute("dfs", 2000)
print(product)
product.show_attributes()

