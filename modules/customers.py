import json
from pathlib import Path

DATA_FILE = Path(__file__).parent.parent / "data" / "customers.json"

def load_customers():
    with open(DATA_FILE, "r") as file:
        customers = json.load(file)

    return customers

def add_customer(name, phone):
    if not name.strip() or not phone.strip():
        print("Name and phone cannot be empty!")
        return False
    customers = load_customers()

    new_customer = {
        "id": max((c["id"] for c in customers), default=0) + 1,
        "name": name,
        "phone": phone
    }

    customers.append(new_customer)

    with open(DATA_FILE, "w") as file:
        json.dump(customers, file, indent=4)

    return True


def delete_customer(customer_id):
    customers = load_customers()

    for customer in customers:
        if customer["id"] == customer_id:
            customers.remove(customer)

            with open(DATA_FILE, "w") as file:
                json.dump(customers, file, indent=4)

            return True

    return False