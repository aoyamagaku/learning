def calculate_fee(transfer_amount):
    if transfer_amount < 1000:
        return transfer_amount * 0.05
    return transfer_amount * 0.02

def make_payment(balance, transfer_amount):
    total_cost = transfer_amount + calculate_fee(transfer_amount)

    if transfer_amount > 0 and balance >= total_cost:
        remaining_balance = balance - total_cost
        return remaining_balance
    return None