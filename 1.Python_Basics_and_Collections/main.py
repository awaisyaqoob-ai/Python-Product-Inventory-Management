
import asyncio
import sys
import os

from services import (
    my_products,
    display_products,
    calculate_inventory_value,
    find_most_expensive_product,
    check_quantity,
    get_unique_categories,
    add_product,
    update_quantity,
    search_by_id,
    calculate_order_total
)

from models import Product, ElectronicsProduct, BankAccount
from storage import load_products, save_products
from product_validation import demonstrate_validation, validate_products_file
from async_await import run_q11, run_q12


# Q6: Custom Exceptions
class MissingProductError(Exception):
    pass


class InvalidPriceError(Exception):
    pass


class InvalidQuantityError(Exception):
    pass


class InsufficientStockError(Exception):
    pass


# Q6: Validate Product Order
def validate_order(products: list, product_id: int, order_quantity: int):
    product = search_by_id(products, product_id)

    if product is None:
        raise MissingProductError("Product does not exist.")

    if product["price"] < 0:
        raise InvalidPriceError("Product price cannot be negative.")

    if product["quantity"] < 0:
        raise InvalidQuantityError("Product quantity cannot be negative.")

    if order_quantity > product["quantity"]:
        raise InsufficientStockError("Insufficient stock.")

    return product


# Main Program
def main():

    # Load products from JSON
    products = load_products(my_products)

    # Correct existing category spelling
    for product in products:
        if product["category"] == "Electonics":
            product["category"] = "Electronics"

    # ==========================================
    # Q1: PYTHON BASICS AND COLLECTIONS
    # ==========================================

    print("\n" + "=" * 55)
    print("Q1. PRODUCT INVENTORY")
    print("=" * 55)

    print("\nAll Products:")
    display_products(products)

    total_value = calculate_inventory_value(products)
    print("\nTotal Inventory Value:", total_value)

    expensive_product = find_most_expensive_product(products)

    print(
        "Most Expensive Product:",
        expensive_product["name"],
        "-",
        expensive_product["price"]
    )

    # ==========================================
    # Q2: COLLECTIONS
    # ==========================================

    print("\n" + "=" * 55)
    print("Q2. COLLECTIONS")
    print("=" * 55)

    low_stock = check_quantity(products)

    if low_stock:
        print("\nProducts Below 5 Units:")
        for product in low_stock:
            print(product["name"], "-", product["quantity"])
    else:
        print("\nNo products below 5 units.")

    print("\nUnique Categories:")
    print(get_unique_categories(products))

    print("\nProduct Dimensions:")

    for product in products:
        print(product["name"], ":", product["dimensions"])

   

    # ==========================================
    # Q3: FUNCTIONS
    # ==========================================

    print("\n" + "=" * 55)
    print("Q3. PRODUCT OPERATIONS")
    print("=" * 55)

    new_product = {
        "Id": 107,
        "name": "Headphones",
        "price": 3000,
        "quantity": 20,
        "category": "Electronics",
        "dimensions": (8, 6, 3)
    }

    if search_by_id(products, 107) is None:
        aded_product = add_product(products, new_product)
        print("\nNew Product Added:", added_product)
    else:
        print("\nProduct 107 already exists.")

    updated_product = update_quantity(products, 101, 30)
    print("\nUpdated Product:", updated_product)

    found_product = search_by_id(products, 101)
    print("\nProduct Found: ", found_product)

    order = [
        {"Id": 101, "quantity": 2},
        {"Id": 102, "quantity": 1}
    ]

    order_total = calculate_order_total(products, order)
    print("\nOrder Total:", order_total)

    # ==========================================
    # Q4: OBJECT-ORIENTED PROGRAMMING
    # ==========================================

    print("\n" + "=" * 55)
    print("Q4. PRODUCT CLASSES AND INHERITANCE")
    print("=" * 55)

    product_object = Product(201, "Laptop", 40000, 10)
    product_object.update_stock(15)

    print("\nUpdated Stock:", product_object.quantity)
    print("Inventory Value:", product_object.calculate_inventory_value())

    electronic_product = ElectronicsProduct(
        202, "Smartphone", 35000, 10, 24
    )

    print("\nElectronics Product:", electronic_product.name)
    print("Warranty Period:", electronic_product.warranty_period, "months")

    # ==========================================
    # Q5: BANK ACCOUNT
    # ==========================================

    print("\n" + "=" * 55)
    print("Q5. BANK ACCOUNT")
    print("=" * 55)

    user_account = BankAccount("12345", "John Doe", 100000)

    print("\nInitial Balance:", user_account.balance)

    if user_account.deposit(50000):
        print("Deposit Successful.")

    print("Balance After Deposit:", user_account.balance)

    if user_account.withdraw(20000):
        print("Withdrawal Successful.")

    print("Balance After Withdrawal:", user_account.balance)

    # ==========================================
    # Q6: EXCEPTION HANDLING
    # ==========================================

    print("\n" + "=" * 55)
    print("Q6. EXCEPTION HANDLING")
    print("=" * 55)

    try:
        validate_order(products, 101, 1000)

    except MissingProductError as error:
        print("Missing Product Error:", error)

    except InvalidPriceError as error:
        print("Invalid Price Error:", error)

    except InvalidQuantityError as error:
        print("Invalid Quantity Error:", error)

    except InsufficientStockError as error:
        print("Custom Exception:", error)

    # ==========================================
    # Q7: JSON FILE HANDLING
    # ==========================================

    print("\n" + "=" * 55)
    print("Q7. JSON FILE HANDLING")
    print("=" * 55)

    save_products(products)

    loaded_products = load_products(products)
    print("Products Loaded Successfully:", len(loaded_products))

    # ==========================================
    # Q8: MODULES, TYPE HINTS AND VIRTUAL ENV
    # ==========================================

    print("\n" + "=" * 55)
    print("Q8. MODULES AND TYPE HINTS")
    print("=" * 55)

    print("Modules Imported Successfully.")

    if sys.prefix != sys.base_prefix:
        print("Virtual Environment: Active")
    else:
        print("Virtual Environment: Not Active")

    if os.path.exists("requirements.txt"):
        print("requirements.txt: Found")
    else:
        print("requirements.txt: Not Found")

    print("Type hints have been added to functions and methods.")

    # ==========================================
    # Q9: PYDANTIC VALIDATION
    # ==========================================

    print("\n" + "=" * 55)
    print("Q9. PYDANTIC VALIDATION")
    print("=" * 55)

    demonstrate_validation()

    # ==========================================
    # Q10: JSON PRODUCT VALIDATION
    # ==========================================

    print("\n" + "=" * 55)
    print("Q10. JSON PRODUCT VALIDATION")
    print("=" * 55)

    validate_products_file()


# Q11 AND Q12: ASYNCHRONOUS PROGRAMMING
async def run_async_sections():

    print("\n" + "=" * 55)
    print("Q11. ASYNCHRONOUS PRODUCT FETCHING")
    print("=" * 55)

    await run_q11()

    print("\n" + "=" * 55)
    print("Q12. ASYNCHRONOUS ORDER PROCESSING")
    print("=" * 55)

    await run_q12()


# Program Entry Point
if __name__ == "__main__":

    main()

    asyncio.run(run_async_sections())

    print("\n" + "=" * 55)
    print("          ASSIGNMENT COMPLETED")
    print("=" * 55)
