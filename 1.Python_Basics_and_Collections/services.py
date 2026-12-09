
from tabulate import tabulate


# Product Data
my_products = [
    {
        'Id': 101,
        'name': 'Laptop',
        'price': 40000,
        'quantity': 4,
        'category': 'Electronics',
        'dimensions': (15, 10, 1)
    },
    {
        'Id': 102,
        'name': 'Smartphone',
        'price': 35000,
        'quantity': 15,
        'category': 'Electronics',
        'dimensions': (6, 3, 0.3)
    },
    {
        'Id': 103,
        'name': 'Watch',
        'price': 2000,
        'quantity': 40,
        'category': 'Electronics',
        'dimensions': (5, 5, 0.5)
    },
    {
        'Id': 104,
        'name': 'Cables',
        'price': 500,
        'quantity': 100,
        'category': 'Electronics',
        'dimensions': (10, 1, 0.1)
    },
    {
        'Id': 105,
        'name': 'Keyboard',
        'price': 1500,
        'quantity': 25,
        'category': 'Electronics',
        'dimensions': (15, 10, 1)
    }
]


# Q1: Display Products
def display_products(products: list) -> None:
    headers = [
        "ID", "Name", "Price",
        "Quantity", "Category", "Dimensions"
    ]

    table_data = []

    for product in products:
        table_data.append([
            product['Id'],
            product['name'],
            product['price'],
            product['quantity'],
            product['category'],
            product['dimensions']
        ])

    print(tabulate(table_data, headers=headers, tablefmt="grid"))


# Q1: Calculate Total Inventory Value
def calculate_inventory_value(products: list) -> float:
    return sum(
        product['price'] * product['quantity']
        for product in products
    )


# Q1: Find Most Expensive Product
def find_most_expensive_product(products: list):
    return max(products, key=lambda product: product['price'])


# Q2: Find Products with Quantity Below Five
def check_quantity(products: list) -> list:
    return [
        product for product in products
        if product['quantity'] < 5
    ]


# Q2: Find Unique Categories
def get_unique_categories(products: list) -> set:
    return {
        product['category'] for product in products
    }


# Q3: Add Product
def add_product(products: list, product: dict) -> dict:
    products.append(product)
    return product


# Q3: Update Product Quantity
def update_quantity(
    products: list,
    product_id: int,
    new_quantity: int
):
    for product in products:
        if product['Id'] == product_id:
            product['quantity'] = new_quantity
            return product

    return None


# Q3: Search Product by ID
def search_by_id(products: list, product_id: int):
    for product in products:
        if product['Id'] == product_id:
            return product

    return None


# Q3: Calculate Order Total
def calculate_order_total(products: list, order: list) -> float:
    total = 0

    for item in order:
        product = search_by_id(products, item['Id'])

        if product:
            total += product['price'] * item['quantity']

    return total
