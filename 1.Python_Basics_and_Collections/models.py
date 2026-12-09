
# Q4: Product Class

class Product:
    def __init__(
        self,
        Id: int,
        name: str,
        price: float,
        quantity: int
    ):
        self.Id = Id
        self.name = name
        self.price = price
        self.quantity = quantity

    # Update product stock
    def update_stock(self, new_quantity: int) -> None:
        self.quantity = new_quantity

    # Calculate inventory value
    def calculate_inventory_value(self) -> float:
        return self.price * self.quantity


# ElectronicsProduct inherits from Product

class ElectronicsProduct(Product):
    def __init__(
        self,
        Id: int,
        name: str,
        price: float,
        quantity: int,
        warranty_period: int
    ):
        super().__init__(Id, name, price, quantity)
        self.warranty_period = warranty_period


# Q5: Bank Account Class

class BankAccount:
    def __init__(
        self,
        account_number: str,
        account_holder: str,
        balance: float = 0
    ):
        self.account_number = account_number
        self.account_holder = account_holder
        self._balance = balance

    # Deposit money
    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            return False

        self._balance += amount
        return True

    # Withdraw money
    def withdraw(self, amount: float) -> bool:
        if amount <= 0 or amount > self._balance:
            return False

        self._balance -= amount
        return True

    # Safely access balance
    @property
    def balance(self) -> float:
        return self._balance