products = [
    {"name": "Laptop", "price": 1200, "category": "Electronics"},
    {"name": "Mouse", "price": 50, "category": "Electronics"},
    {"name": "Desk", "price": 300, "category": "Furniture"},
    {"name": "Chair", "price": 150, "category": "Furniture"},
    {"name": "Monitor", "price": 400, "category": "Electronics"}
]

prices = list(map(lambda product: product["price"], products))
new_prices = list(map(lambda price: round(price * 1.10), prices))
discount = list(map(lambda product: round(product["price"] * 0.8), products))
names = list(map(lambda product: product["name"].upper(), products))
products_ = list(map
                 (lambda product: {"name": product["name"], "price": round(product["price"] * 1.1)}, products))
