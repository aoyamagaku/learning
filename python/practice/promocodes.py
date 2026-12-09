promocodes = [
    {"code": "SALE10", "discount": 10, "is_active": True},
    {"code": "SALE20", "discount": 20, "is_active": False},
    {"code": "SALE30", "discount": 30, "is_active": True},
]

def find_promocode(promocodes, code):
    for promocode in promocodes:
        if code == promocode["code"]:
            return promocode
    return None

def apply_discount(promocodes, code, order_price):
    promocode = find_promocode(promocodes, code)
    if promocode is not None:
        discount = 1 - (promocode["discount"] * 0.01)
        if order_price > 0 and promocode["is_active"] == True:
            total = order_price * discount
            return total
    return None

# discount_percent = promocode["discount"]
#             discount_amount = order_price * discount_percent / 100
#             return order_price - discount_amount

assert find_promocode(promocodes, "SALE10") == promocodes[0]
assert find_promocode(promocodes, "TEST") is None

assert apply_discount(promocodes, "SALE10", 1000) == 900
assert apply_discount(promocodes, "SALE30", 1000) == 700
assert apply_discount(promocodes, "SALE20", 1000) is None
assert apply_discount(promocodes, "TEST", 1000) is None
assert apply_discount(promocodes, "SALE10", 0) is None
assert apply_discount(promocodes, "SALE10", -500) is None

print("Все тесты пройдены!")