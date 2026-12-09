
import json


FILE_NAME = "products.json"


# Q7: Load Products from JSON
def load_products(default_products: list) -> list:
    try:
        with open(FILE_NAME, "r") as file:
            products = json.load(file)

    except FileNotFoundError:
        print("File does not exist. Using default products.")
        return default_products

    except json.JSONDecodeError:
        print("Invalid JSON file. Using default products.")
        return default_products

    # Convert dimensions lists back into tuples
    for product in products:
        if "dimensions" in product:
            product["dimensions"] = tuple(product["dimensions"])

    return products


# Q7: Save Products to JSON
def save_products(products: list) -> None:
    try:
        # Convert tuples into lists for JSON storage
        json_products = []

        for product in products:
            new_product = product.copy()

            if "dimensions" in new_product:
                new_product["dimensions"] = list(
                    new_product["dimensions"]
                )

            json_products.append(new_product)

        with open(FILE_NAME, "w") as file:
            json.dump(json_products, file, indent=4)

        print("Products saved successfully!")

    except OSError:
        print("Could not save products to file.")
