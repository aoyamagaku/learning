class HotelRoom:
    def __init__(self, number, price, is_booked = False):
        self.number = number
        self.price = price
        self.is_booked = is_booked

    def calculate_cost(self, days):
        if days > 0:
            return days * self.price
        raise ValueError("Неверное значение")

    def book(self, days, money):
        if days > 0:
            balance = money - self.calculate_cost(days)
            if not self.is_booked and balance >= 0:
                self.is_booked = True
                return balance
        return None

    def cancel_booking(self):
        if self.is_booked:
            self.is_booked = False
            return True
        return False

room = HotelRoom(101, 2000)

assert room.book(0, 10000) is None
assert room.calculate_cost(3) == 6000
assert room.book(3, 1000) is None
assert room.is_booked is False

assert room.book(3, 10000) == 4000
assert room.is_booked is True
assert room.book(2, 10000) is None

assert room.cancel_booking() is True
assert room.is_booked is False
assert room.cancel_booking() is False