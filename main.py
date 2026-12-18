import config
from modules.products import load_products, add_product, delete_product, search_product, update_product
from modules.customers import load_customers, add_customer, delete_customer
from modules.orders import create_order, view_orders
from modules.reports import total_revenue, total_orders, average_order_value, total_products_sold
from modules.reports import low_stock_products
while True:
    print("\n===== StoreFlow =====")
    print("1. Add Product")
    print("2. View All Products")
    print("3. Delete Product")
    print("4. Search Product")
    print("5. Update Product")
    print("6. Delete Customer")
    print("7. Add Customer")
    print("8. View All Customers")
    print("9. View All Orders")
    print("10. Create Order")
    print("11. Exit")    
    
    

    choice = input("Choose an option: ")



    if choice == "1":
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))

        result = add_product(name, price, quantity)

        if result:
            print("Product added successfully!")
        else:
            print("Product was not added!")    

 
    elif choice == "2":
        products = load_products()

        for product in products:
            print("ID:", product["id"])
            print("Name:", product["name"])
            print("Price:", product["price"], config.CURRENCY)
            print("Quantity:", product["quantity"])
            if product["quantity"] <= config.LOW_STOCK_LIMIT:
                print("WARNING: Low stock!")
    elif choice == "3":
        product_id = int(input("Enter product ID to delete: "))
        result = delete_product(product_id)

        if result:
            print("Product deleted successfully!")
        else:
            print("Product ID not found!")
    


    elif choice == "4":
        name = input("Enter product name to search: ")
        product = search_product(name)

        if product:
            print("Product found!")
            print("ID:", product["id"])
            print("Name:", product["name"])
            print("Price:", product["price"], config.CURRENCY)
            print("Quantity:", product["quantity"])
        else:
            print("Product not found!")    

    elif choice == "5":
        product_id = int(input("Enter product ID: "))
        new_price = float(input("Enter new price: "))
        new_quantity = int(input("Enter new quantity: "))

        if new_price <= 0 or new_quantity <= 0:
            print("Price and quantity must be greater than zero!")
        else:
            result = update_product(product_id, new_price, new_quantity)

            if result:
                print("Product updated successfully!")
            else:
                print("Product ID not found!")

    elif choice == "6":
        customer_id = int(input("Enter customer ID to delete: "))
        result = delete_customer(customer_id)

        if result:
            print("Customer deleted successfully!")
        else:
            print("Customer ID not found!")        

   

    
    elif choice == "7":        
             
        name = input("Enter customer name: ")
        phone = input("Enter customer phone: ")

        result = add_customer(name, phone)

        if result:
            print("Customer added successfully!")


    elif choice == "8":
        customers = load_customers()

        if customers:
            for customer in customers:
                print("ID:", customer["id"])
                print("Name:", customer["name"])
                print("Phone:", customer["phone"])
                print("-------------------")
        else:
            print("No customers found!")

    elif choice == "9":
      view_orders()        

    elif choice == "10":
        customer_id = int(input("Enter customer ID: "))
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity: "))

        result = create_order(customer_id, product_id, quantity)

        if result:
            print("Order created successfully!")
        else:
            print("Order was not created!")


    elif choice == "11":
        print("Goodbye!")
        break

        

    else:
        print("Invalid choice!")



print("Total Revenue:", total_revenue(), "RMB")
print("Total Orders:", total_orders())
print("Average Order Value:", average_order_value(), "RMB")
print("Total Products Sold:", total_products_sold())
print("\nLow Stock Products:")

for product in low_stock_products():
    print(product["name"], "-", product["quantity"], "units")