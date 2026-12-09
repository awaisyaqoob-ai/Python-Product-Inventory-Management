# Python Product Inventory Management

A Python project that brings together product inventory operations and core Python programming concepts through a practical inventory-management example.

## Project Overview

This project demonstrates 12 assignment topics, from Python fundamentals to asynchronous programming. The main program runs the demonstrations in sequence and uses separate modules to keep product operations, data models, JSON storage, validation, and asynchronous tasks organized.

## Topics Covered

1. **Python Basics and Collections** – product records, displaying inventory, calculating total inventory value, and finding the most expensive product.
2. **Collections** – checking low-stock products, working with unique categories, and handling product dimensions.
3. **Functions** – adding products, updating quantities, searching by ID, and calculating order totals.
4. **Object-Oriented Programming** – product classes and inheritance.
5. **Bank Account Class** – deposit and withdrawal methods with balance updates.
6. **Exception Handling** – custom exceptions and order/stock validation.
7. **JSON File Handling** – loading and saving product data.
8. **Modules, Type Hints, and Virtual Environments** – splitting code into modules, using type hints, and checking the active environment.
9. **Pydantic Validation** – validating product fields with a Pydantic model.
10. **JSON Product Validation** – validating product records loaded from a JSON file and saving valid records.
11. **Asynchronous Product Fetching** – comparing sequential and concurrent asynchronous tasks.
12. **Asynchronous Order Processing** – using an asynchronous timeout while processing an order.

## Project Structure

```text
Python-Product-Inventory-Management/
│
├── 1.Python_Basics_and_Collections/
│   ├── main.py
│   ├── services.py
│   ├── models.py
│   ├── storage.py
│   ├── product_validation.py
│   └── async_await.py
│
├── products.json
├── valid_products.json
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies Used

- Python 3.12
- Pydantic
- Tabulate
- asyncio (Python standard library)
- JSON

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/awaisyaqoob-ai/Python-Product-Inventory-Management.git
cd Python-Product-Inventory-Management
```

### 2. Create and activate a virtual environment

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the project

Run the main file from the repository root:

```bash
python 1.Python_Basics_and_Collections/main.py
```

The program uses the JSON files in the repository for product data and validation examples.

## Author

**Awais Yaqoob**

- GitHub: [awaisyaqoob-ai](https://github.com/awaisyaqoob-ai)
- LinkedIn: [Awais Yaqoob](https://linkedin.com/in/awais-yaqoob-ai)

---

This project was completed as part of Python programming practice and assignment work.
