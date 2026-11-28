orders = [
    {"order_id": 101, "user_id": 1, "amount": 1500},
    {"order_id": 102, "user_id": 2, "amount": 4500},
    {"order_id": 103, "user_id": 1, "amount": 2500},
    {"order_id": 104, "user_id": 3, "amount": 700},
    {"order_id": 107, "user_id": 2, "amount": 6000},
    {"order_id": 106, "user_id": 5, "amount": 6000},
]

max_order = max(orders, key=lambda order: order["amount"])
min_order = min(orders, key=lambda order: order["amount"])
max_order_id = max(orders, key=lambda order: order["order_id"])
max_amount_min_order_id = max(orders, key=lambda order: (order["amount"], -order["order_id"]))
print("Самый дорогой заказ: ", max_order)
print("Самый дешёвый заказ: ", min_order)
print("Самый большой order_id: ", max_order_id)
print("Сравнение по сумме или по order_id ", max_amount_min_order_id)
