
import config
from modules.orders import load_orders
from modules.products import load_products
def total_revenue():
    orders = load_orders()
    revenue = 0

    for order in orders:
        revenue += order["total_price"]

    return revenue


def total_orders():
    orders = load_orders()
    return len(orders)

def average_order_value():
    orders = load_orders()

    if len(orders) == 0:
        return 0

    return total_revenue() / len(orders)


def total_products_sold():
    orders = load_orders()
    quantity = 0

    for order in orders:
        quantity += order["quantity"]

    return quantity

def low_stock_products():
    products = load_products()
    low_stock = []

    for product in products:
        if product["quantity"] <= config.LOW_STOCK_LIMIT:
            low_stock.append(product)

    return low_stock