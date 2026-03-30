from logger import log
carts = {}
def add_to_cart(user, pid, qty):
    if user not in carts:
        carts[user] = {}
    user_cart = carts[user]
    user_cart[pid] = user_cart.get(pid, 0) + qty
def view_cart(user):
    return carts.get(user, {})
def clear_cart(user):
    carts[user] = {}