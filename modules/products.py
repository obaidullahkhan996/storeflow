import json
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "products.json"

def load_products():
    with open(DATA_FILE, "r") as file:
        products = json.load(file)

    return products

def add_product(name, price, quantity):
    if not name.strip() or price <= 0 or quantity <= 0:
        print("Invalid product details!")
        return False
    
    products = load_products()
    new_product = {
    "name": name,
    "id": max((p["id"] for p in products), default=0) + 1,
    "price": price,
    "quantity": quantity
}
    products.append(new_product)

    with open(DATA_FILE, "w") as file:
        json.dump(products, file, indent=4)

    return True


def delete_product(product_id):
    products = load_products()

    for product in products:
        if product["id"] == product_id:
            products.remove(product)

            with open(DATA_FILE, "w") as file:
                json.dump(products, file, indent=4)

            return True

    return False

def search_product(name):
    products = load_products()

    for product in products:
        if product["name"].lower() == name.lower():
            return product

    return None   

def update_product(product_id, new_price, new_quantity):
    if new_price <= 0 or new_quantity <= 0:
        print("Price and quantity must be greater than zero!")
        return False
    products = load_products()

    for product in products:
        if product["id"] == product_id:
            product["price"] = new_price
            product["quantity"] = new_quantity

            

            with open(DATA_FILE, "w") as file:
                json.dump(products, file, indent=4)
            

            return True

    return False

def save_products(products):
    with open(DATA_FILE, "w") as file:
        json.dump(products, file, indent=4)

