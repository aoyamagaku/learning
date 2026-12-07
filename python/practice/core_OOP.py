# def calculate_total(price, quantity):
#     if quantity >= 5:
#         return (price * quantity) * 0.90
#     return price * quantity
#
# def create_order(price, quantity, stock, money):
#     balance = money - calculate_total(price, quantity)
#     if price > 0 and 0 < quantity <= stock and balance >= 0:
#         return balance
#     return None
# def check_access(age, role, is_blocked):
#     if is_blocked:
#         return "Blocked"
#     if role == "admin":
#         return "Access granted"
#     if age >= 18 and (role == "moderator" or role == "user"):
#         return "Access granted"
#     return "Access denied"

products = [
    {"name": "Laptop", "price": 80000, "in_stock": True},
    {"name": "Mouse", "price": 2000, "in_stock": False},
    {"name": "Keyboard", "price": 5000, "in_stock": True},
    {"name": "Monitor", "price": 25000, "in_stock": True},
]

def get_available_products(products, max_price):
    new_list =[]
    for product in products:
        if product["in_stock"] and max_price >= product["price"]:
            new_list.append(product)
    return sorted(new_list, key=lambda product: product["price"])


assert get_available_products(products[::-1], 30000) == [
    {"name": "Keyboard", "price": 5000, "in_stock": True},
    {"name": "Monitor", "price": 25000, "in_stock": True},
]

assert get_available_products(products, 1000) == []

# Оставить только товары, которые есть в наличии.
# Цена товара не должна превышать max_price.
# Отсортировать подходящие товары по цене от меньшей к большей.
# Вернуть новый список товаров.