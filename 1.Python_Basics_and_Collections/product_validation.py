
import json
from pydantic import BaseModel, Field, ValidationError


# Q9: Create Pydantic Product Model
class Product(BaseModel):
    Id: int
    name: str = Field(min_length=1)
    price: float = Field(ge=0)
    quantity: int = Field(ge=0)
    category: str


# Q9: Demonstrate Product Validation
def demonstrate_validation():

    valid_product = {
        "Id": 101,
        "name": "Laptop",
        "price": 40000,
        "quantity": 30,
        "category": "Electronics"
    }

    print("\nValid Product:")
    print(Product(**valid_product))

    invalid_product = {
        "Id": 102,
        "name": "",
        "price": -500,
        "quantity": -10,
        "category": "Electronics"
    }

    try:
        Product(**invalid_product)

    except ValidationError as e:
        print("\nInvalid Product:")
        for error in e.errors():
            print(error["loc"][0], ":", error["msg"])


# Q10: Read and Validate Products from JSON
def validate_products_file():

    try:
        with open("products.json", "r") as file:
            products = json.load(file)

    except FileNotFoundError:
        print("Products JSON file not found.")
        return

    except json.JSONDecodeError:
        print("Invalid JSON file.")
        return

    valid_products = []

    for product in products:
        try:
            validated_product = Product(**product)
            valid_products.append(validated_product.model_dump())

        except ValidationError as e:
            print("\nInvalid Product:", product.get("Id"))
            for error in e.errors():
                print(error["loc"][0], ":", error["msg"])

    print("\nValid Products:")
    print(valid_products)

    with open("valid_products.json", "w") as file:
        json.dump(valid_products, file, indent=4)

    print("\nValid products saved successfully!")
    print("Total Valid Products:", len(valid_products))
    print("Total Invalid Products:", len(products) - len(valid_products))
