import threading
from product_service import add_product, view_products, products, low_stock_alert
from cart_service import add_to_cart, view_cart, carts
from order_service import place_order, view_orders, cancel_order
def simulate_users():
    threads = []
    for user in carts.keys():
        def task(u=user):
            print(f"{u} placing order...")
            place_order(u)
        t = threading.Thread(target=task)
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
def menu():
    while True:
        print("\n1. Add Product")
        print("2. View Products")
        print("3. Add to Cart")
        print("4. View Cart")
        print("5. Place Order")
        print("6. Exit")
        print("7. View Orders")
        print("8. Cancel Order")
        print("9. Low Stock Alert")
        print("10. Simulate Users")
        choice = input("Enter choice: ")
        if choice == "1":
            pid = input("Product ID: ")
            name = input("Name: ")
            try:
                stock = int(input("Stock: "))
                price = float(input("Price: "))
            except:
                print("Invalid input")
                continue
            if add_product(pid, name, stock, price):
                print("Product added")
        elif choice == "2":
            view_products()
        elif choice == "3":
            user = input("User: ")
            pid = input("Product ID: ")
            if pid not in products:
                print("Product not found")
                continue
            try:
                qty = int(input("Quantity: "))
                if qty <= 0:
                    print("Invalid quantity")
                    continue
            except:
                print("Invalid input")
                continue
            add_to_cart(user, pid, qty)
            print("Added to cart")
        elif choice == "4":
            user = input("User: ")
            cart = view_cart(user)
            if not cart:
                print("Cart empty")
            else:
                for pid, qty in cart.items():
                    print(f"{pid} -> {qty}")
        elif choice == "5":
            user = input("User: ")
            place_order(user)
        elif choice == "6":
            break
        elif choice == "7":
            view_orders()
        elif choice == "8":
            oid = int(input("Order ID: "))
            cancel_order(oid)
        elif choice == "9":
            low_stock_alert()
        elif choice == "10":
            simulate_users()
        else:
            print("Invalid option")
menu()