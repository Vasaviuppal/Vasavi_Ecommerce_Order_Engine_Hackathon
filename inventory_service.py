from product_service import products
import threading
lock = threading.Lock()
def check_stock(pid, qty):
    return products.get(pid, {}).get("stock", 0) >= qty
def reduce_stock(pid, qty):
    with lock:
        products[pid]["stock"] -= qty
def restore_stock(pid, qty):
    with lock:
        products[pid]["stock"] += qty