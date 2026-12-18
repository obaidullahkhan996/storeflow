# StoreFlow – Store Management System

StoreFlow is a Python desktop application designed to make basic store management easier. It provides a simple graphical interface for managing products, customers, orders, and sales reports.

## Features

- **Dashboard:** View important store statistics.
- **Product Management:** Add, view, and delete products.
- **Customer Management:** Add, view, and delete customers.
- **Order Management:** Create and view customer orders.
- **Sales Reports:** Track revenue, orders, average order value, products sold, and low-stock products.
- **Data Storage:** Store information locally using JSON files.

## Technologies Used

- Python
- CustomTkinter
- JSON

## Project Structure

```text
storeflow/
├── data/
├── modules/
├── reports/
├── tests/
├── logs/
├── config.py
├── gui.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

1. Clone or download this repository.
2. Install the required package:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
python gui.py
```

## Data Storage

StoreFlow saves products, customers, and orders locally in JSON files inside the `data` folder.

## Project Status

The main GUI pages and core store management features are implemented. Further improvements may be added in future versions.

## Author

**Obaid Ullah**

GitHub: [@obaidullahkhan996](https://github.com/obaidullahkhan996)