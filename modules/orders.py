import json
from pathlib import Path
from modules.customers import load_customers
from modules.products import load_products, save_products


DATA_FILE = Path(__file__).parent.parent / "data" / "orders.json"

def load_orders():
    with open(DATA_FILE, "r") as file:
        orders = json.load(file)

    return orders

def create_order(customer_id, product_id, quantity):
    orders = load_orders()
    if quantity <= 0:
        print("Quantity must be greater than zero!")
        return False


    customers = load_customers()
    products = load_products()

    customer_exists = any(c["id"] == customer_id for c in customers)
    product_exists = any(p["id"] == product_id for p in products)

    if not customer_exists:
        print("Customer not found!")
        return False

    if not product_exists:
        print("Product not found!")
        return False
    product = next(p for p in products if p["id"] == product_id)

    if quantity > product["quantity"]:
        print("Not enough stock available!")
        return False
    total_price = product["price"] * quantity

    

    new_order = {
        "id": len(orders) + 1,
        "customer_id": customer_id,
        "product_id": product_id,
        "quantity": quantity,
        "total_price": total_price
    }

    orders.append(new_order)
    product["quantity"] -= quantity

    save_products(products)

    with open(DATA_FILE, "w") as file:
        json.dump(orders, file, indent=4)
    return True    

def view_orders():
    orders = load_orders()
    customers = load_customers()
    products = load_products()

    if orders:
        for order in orders:
            customer = next(
                c for c in customers
                if c["id"] == order["customer_id"]
            )

            product = next(
                p for p in products
                if p["id"] == order["product_id"]
            )

            print("Order ID:", order["id"])
            print("Customer:", customer["name"])
            print("Product:", product["name"])
            print("Quantity:", order["quantity"])
            print("Total Price:", order["total_price"], "RMB")
            print("-------------------")
    else:
        print("No orders found!")