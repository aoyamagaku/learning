orders = [
    {"id": 1, "price": 1500, "status": "paid"},
    {"id": 2, "price": 3000, "status": "cancelled"},
    {"id": 3, "price": 2500, "status": "paid"},
    {"id": 4, "price": 1000, "status": "pending"},
    {"id": 5, "price": 500, "status": "paid"},
]

def get_order_statistics(orders):
    paid_count = 0
    total_revenue = 0

    for order in orders:
        if order["status"] == "paid":
            paid_count += 1
            total_revenue += order["price"]

    if paid_count == 0:
        average_price = 0
    else:
        average_price = total_revenue / paid_count

    return {
        "paid_count": paid_count,
        "total_revenue": total_revenue,
        "average_price": average_price,
    }
