
import customtkinter as ctk
import config
from modules.products import load_products, add_product, delete_product
from modules.customers import load_customers, add_customer, delete_customer
from modules.orders import load_orders, create_order
from modules.reports import (
    total_revenue,
    total_orders,
    total_products_sold,
    average_order_value,
    low_stock_products
)
# Window settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Create window
app = ctk.CTk()
app.title("StoreFlow")
app.geometry("900x600")

# Heading


# Create sidebar
sidebar = ctk.CTkFrame(app, width=200, corner_radius=0)
sidebar.pack(side="left", fill="y")
# Main content area
main_area = ctk.CTkFrame(app)
main_area.pack(side="right", fill="both", expand=True, padx=10, pady=10)

def show_dashboard():

    for widget in main_area.winfo_children():
        widget.destroy()

    heading = ctk.CTkLabel(
        main_area,
        text="Dashboard",
        font=("Arial", 28, "bold")
    )
    heading.pack(pady=30)

    stats = ctk.CTkFrame(main_area, fg_color="transparent")
    stats.pack(fill="both", expand=True, padx=20, pady=20)

    stats.grid_columnconfigure((0, 1), weight=1)
    stats.grid_rowconfigure((0, 1), weight=1)

    revenue_card = ctk.CTkFrame(
    stats,
    fg_color="#1F2937",
    corner_radius=15
)
    revenue_card.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
    revenue_title = ctk.CTkLabel(
    revenue_card,
    text="Total Revenue",
    font=("Arial", 16)
)
    revenue_title.pack(pady=(20, 5))

    revenue_value = ctk.CTkLabel(
    revenue_card,
    text=f"{config.CURRENCY} {total_revenue()}",
    font=("Arial", 24, "bold")
)
    revenue_value.pack(pady=10)

    orders_card = ctk.CTkFrame(
    stats,
    fg_color="#1F2937",
    corner_radius=15
)
    orders_card.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")


    orders_title = ctk.CTkLabel(
    orders_card,
    text="Total Orders",
    font=("Arial", 16)
)
    orders_title.pack(pady=(20, 5))

    orders_value = ctk.CTkLabel(
    orders_card,
    text=str(total_orders()),
    font=("Arial", 24, "bold")
)
    orders_value.pack(pady=10)

    products_card = ctk.CTkFrame(
    stats,
    fg_color="#1F2937",
    corner_radius=15
)
    products_card.grid(row=1, column=0, padx=15, pady=15, sticky="nsew")


    products_title = ctk.CTkLabel(
    products_card,
    text="Products Sold",
    font=("Arial", 16)
)
    products_title.pack(pady=(20, 5))


    products_value = ctk.CTkLabel(
    products_card,
    text=str(total_products_sold()),
    font=("Arial", 24, "bold")
)
    products_value.pack(pady=10)

    average_card = ctk.CTkFrame(
    stats,
    fg_color="#1F2937",
    corner_radius=15
)
    average_card.grid(row=1, column=1, padx=15, pady=15, sticky="nsew")

    average_title = ctk.CTkLabel(
    average_card,
    text="Average Order Value",
    font=("Arial", 16)
)
    average_title.pack(pady=(20, 5))

    average_value = ctk.CTkLabel(
    average_card,
    text=f"{config.CURRENCY} {average_order_value():.2f}",
    font=("Arial", 24, "bold")
)
    average_value.pack(pady=10)







    
    main_area.update_idletasks()







def show_products():
    for widget in main_area.winfo_children():
        widget.destroy()

    heading = ctk.CTkLabel(main_area, text="Products", font=("Arial", 28, "bold"))
    heading.pack(pady=20)

    status_label = ctk.CTkLabel(main_area, text="")
    status_label.pack(pady=5)

    name_entry = ctk.CTkEntry(main_area, placeholder_text="Product Name")
    name_entry.pack(pady=10)

    price_entry = ctk.CTkEntry(main_area, placeholder_text="Price")
    price_entry.pack(pady=10)

    quantity_entry = ctk.CTkEntry(main_area, placeholder_text="Quantity")
    quantity_entry.pack(pady=10)
    delete_id_entry = ctk.CTkEntry(
    main_area,
    placeholder_text="Product ID to delete"
)
    delete_id_entry.pack(pady=10)

    def save_new_product():
        name = name_entry.get()
        try:
            price = float(price_entry.get())
            quantity = int(quantity_entry.get())
        except ValueError:
            status_label.configure(text="Enter valid numbers!", text_color="red")
            return

        result = add_product(name, price, quantity)

        if result:
            show_products()
        else:
            status_label.configure(text="Invalid product details!", text_color="red")

    add_btn = ctk.CTkButton(main_area, text="Add Product", command=save_new_product)
    def remove_product():
        try:
            product_id = int(delete_id_entry.get())
        except ValueError:
            status_label.configure(
                text="Enter a valid Product ID!",
                text_color="red"
            )
            return

        result = delete_product(product_id)

        if result:
            show_products()
        else:
            status_label.configure(
                text="Product not found!",
                text_color="red"
            )
    add_btn.pack(pady=10)
    delete_btn = ctk.CTkButton(
    main_area,
    text="Delete Product",
    command=remove_product
)
    delete_btn.pack(pady=10)

    products = load_products()
    product_frame = ctk.CTkScrollableFrame(
    main_area,
    width=600,
    height=300
)
    product_frame.pack(pady=10, padx=20, fill="both", expand=True)

    for product in products:
        product_label = ctk.CTkLabel(
            product_frame,
            text=f"ID: {product['id']} | {product['name']} | Price: {config.CURRENCY} {product['price']} | Stock: {product['quantity']}",
            font=("Arial", 15)
        )
        product_label.pack(pady=8)


def show_customers():
    for widget in main_area.winfo_children():
        widget.destroy()

    heading = ctk.CTkLabel(
        main_area,
        text="Customers",
        font=("Arial", 28, "bold")
    )
    heading.pack(pady=20)

    status_label = ctk.CTkLabel(main_area, text="")
    status_label.pack(pady=5)

    name_entry = ctk.CTkEntry(
        main_area,
        placeholder_text="Customer Name"
    )
    name_entry.pack(pady=10)

    phone_entry = ctk.CTkEntry(
        main_area,
        placeholder_text="Phone Number"
    )
    phone_entry.pack(pady=10) 
    delete_id_entry = ctk.CTkEntry(
    main_area,
    placeholder_text="Customer ID to delete"
)
    delete_id_entry.pack(pady=10) 

    def save_new_customer():
        name = name_entry.get()
        phone = phone_entry.get()

        result = add_customer(name, phone)

        if result:
            show_customers()
        else:
            status_label.configure(
                text="Name and phone cannot be empty!",
                text_color="red"
            )
    def remove_customer():
        try:
            customer_id = int(delete_id_entry.get())
        except ValueError:
            status_label.configure(
                text="Enter a valid Customer ID!",
                text_color="red"
            )
            return

        result = delete_customer(customer_id)

        if result:
            show_customers()
        else:
            status_label.configure(
                text="Customer not found!",
                text_color="red"
            )        

    add_btn = ctk.CTkButton(
        main_area,
        text="Add Customer",
        command=save_new_customer
    )
    add_btn.pack(pady=10)  
    delete_btn = ctk.CTkButton(
        main_area,
        text="Delete Customer",
        command=remove_customer
    )
    delete_btn.pack(pady=10)

 

    customer_frame = ctk.CTkScrollableFrame(main_area, width=600, height=300)
    customer_frame.pack(pady=10, padx=20, fill="both", expand=True)

    customers = load_customers()

    for customer in customers:
        customer_label = ctk.CTkLabel(
            customer_frame,
            text=f"ID: {customer['id']} | Name: {customer['name']} | Phone: {customer['phone']}",
            font=("Arial", 15)
        )
        customer_label.pack(pady=8)
def show_orders():
    for widget in main_area.winfo_children():
        widget.destroy()

    heading = ctk.CTkLabel(
        main_area,
        text="Orders",
        font=("Arial", 28, "bold")
    )
    heading.pack(pady=20)   
    status_label = ctk.CTkLabel(main_area, text="")
    status_label.pack(pady=5)

    customer_id_entry = ctk.CTkEntry(
    main_area,
    placeholder_text="Customer ID"
)
    customer_id_entry.pack(pady=10) 
    product_id_entry = ctk.CTkEntry(
    main_area,
    placeholder_text="Product ID"
    )
    product_id_entry.pack(pady=10) 

    quantity_entry = ctk.CTkEntry(
    main_area,
    placeholder_text="Quantity"
    )
    quantity_entry.pack(pady=10)
    def save_order():
        try:
            customer_id = int(customer_id_entry.get())
            product_id = int(product_id_entry.get())
            quantity = int(quantity_entry.get())
        except ValueError:
            status_label.configure(
                text="Enter valid numbers!",
                text_color="red"
            )
            return

        result = create_order(customer_id, product_id, quantity)

        if result:
            show_orders()
          
            
        else:
            status_label.configure(
                text="Order failed! Check customer, product, and stock.",
                text_color="red"
            )
    order_btn = ctk.CTkButton(
    main_area,
    text="Create Order",
    command=save_order
)
    order_btn.pack(pady=10)     
    order_frame = ctk.CTkScrollableFrame(main_area, width=600, height=250)
    order_frame.pack(pady=10, padx=20, fill="both", expand=True)

    orders = load_orders()

    for order in orders:
        order_label = ctk.CTkLabel(
            order_frame,
            text=f"Order ID: {order['id']} | Customer ID: {order['customer_id']} | Product ID: {order['product_id']} | Quantity: {order['quantity']} | Total: {config.CURRENCY} {order['total_price']}",
            font=("Arial", 14)
        )
        order_label.pack(pady=8) 

def show_reports():
    for widget in main_area.winfo_children():
        widget.destroy()

    heading = ctk.CTkLabel(
        main_area,
        text="Reports",
        font=("Arial", 28, "bold")
    )
    heading.pack(pady=20)

    revenue = total_revenue()
    orders = total_orders()
    average = average_order_value()
    sold = total_products_sold()
    low_stock = low_stock_products()

    # Report statistics
    report_text = f"""
    Total Revenue: {config.CURRENCY} {revenue}
    Total Orders: {orders}
    Average Order Value: {config.CURRENCY} {average}
    Products Sold: {sold}
    """

    report_label = ctk.CTkLabel(
        main_area,
        text=report_text,
        font=("Arial", 18),
        justify="left"
    )
    report_label.pack(pady=20)   
    low_stock_heading = ctk.CTkLabel(
    main_area,
    text="Low Stock Products",
    font=("Arial", 20, "bold")
    )
    low_stock_heading.pack(pady=10)

    for product in low_stock:
        product_label = ctk.CTkLabel(
            main_area,
            text=f"{product['name']} - Remaining: {product['quantity']}",
            font=("Arial", 15)
        )
        product_label.pack(pady=5)       



# Sidebar heading
logo = ctk.CTkLabel(
    sidebar,
    text="StoreFlow",
    font=("Arial", 22, "bold")
)
logo.pack(pady=30)
# Dashboard button
dashboard_btn = ctk.CTkButton(
    sidebar,
    text="Dashboard",
    command=show_dashboard
)
dashboard_btn.pack(pady=10)
# Products button
Products_btn = ctk.CTkButton(
    sidebar,
    text="Products",
    command=show_products
    

)
Products_btn.pack(pady=10)

# Customers button
Customers_btn = ctk.CTkButton(
    sidebar,
    text="Customers",
    command=show_customers



)

Customers_btn.pack(pady=10)

# Orders button
orders_btn = ctk.CTkButton(
    sidebar,
    text="Orders",
    command=show_orders
)
orders_btn.pack(pady=10)

# Reports button
reports_btn = ctk.CTkButton(
    sidebar,
    text="Reports",
    command=show_reports
)
reports_btn.pack(pady=10)

show_dashboard()
app.mainloop()