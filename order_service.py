from cart_service import view_cart, clear_cart
from inventory_service import check_stock, reduce_stock, restore_stock
from payment_service import process_payment
from models import OrderState
from logger import log
orders = {}
def place_order(user):
    cart = view_cart(user)
    if not cart:
        print("Cart is empty")
        return False
    reserved = []
    try:
        for pid, qty in cart.items():
            if not check_stock(pid, qty):
                raise Exception("Not enough stock")
            reduce_stock(pid, qty)
            reserved.append((pid, qty))
        if not process_payment():
            raise Exception("Payment failed")
        order_id = len(orders) + 1
        orders[order_id] = {
            "user": user,
            "items": cart.copy(),
            "state": OrderState.PAID.value
        }
        clear_cart(user)
        log(f"{user} placed order {order_id}")
        print(f"Order placed successfully: {order_id}")
        return True
    except Exception as e:
        for pid, qty in reserved:
            restore_stock(pid, qty)
        print("Order failed:", str(e))
        return False
def view_orders():
    if not orders:
        print("No orders found")
        return
    for oid, data in orders.items():
        print(f"Order {oid} -> {data}")
def cancel_order(order_id):
    if order_id not in orders:
        print("Invalid order ID")
        return
    order = orders[order_id]
    for pid, qty in order["items"].items():
        restore_stock(pid, qty)
    order["state"] = OrderState.CANCELLED.value
    print(f"Order {order_id} cancelled")