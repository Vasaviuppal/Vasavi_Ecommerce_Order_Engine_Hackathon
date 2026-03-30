products = {}
def add_product(pid, name, stock, price):
    if pid in products:
        print("Product ID already exists")
        return False
    if stock < 0 or price < 0:
        print("Invalid stock or price")
        return False
    products[pid] = {
        "name": name,
        "stock": stock,
        "price": price
    }
    return True
def view_products():
    if not products:
        print("No products available")
        return
    for pid, data in products.items():
        print(f"{pid} -> {data}")
def low_stock_alert(threshold=5):
    found = False
    for pid, data in products.items():
        if data["stock"] <= threshold:
            print(f"Low stock -> {pid}: {data['stock']}")
            found = True
    if not found:
        print("No low stock products")