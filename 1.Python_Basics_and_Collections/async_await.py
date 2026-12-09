
import asyncio
import time


# Q11: Fetch Product Asynchronously
async def fetch_product(product_id: int) -> dict:
    print(f"Fetching Product {product_id}...")

    await asyncio.sleep(2)

    product = {
        "id": product_id,
        "name": f"Product {product_id}",
        "price": 1000 * product_id
    }

    return product


# Q11: Fetch Products Sequentially
async def sequential_fetch() -> None:
    start_time = time.perf_counter()

    product1 = await fetch_product(101)
    product2 = await fetch_product(102)
    product3 = await fetch_product(103)

    end_time = time.perf_counter()

    print("\nSequential Results:")
    print(product1)
    print(product2)
    print(product3)

    print(
        "Sequential Time:",
        round(end_time - start_time, 2),
        "seconds"
    )


# Q11: Fetch Products Concurrently
async def concurrent_fetch() -> None:
    start_time = time.perf_counter()

    products = await asyncio.gather(
        fetch_product(101),
        fetch_product(102),
        fetch_product(103)
    )

    end_time = time.perf_counter()

    print("\nConcurrent Results:")

    for product in products:
        print(product)

    print(
        "Concurrent Time:",
        round(end_time - start_time, 2),
        "seconds"
    )


# Q11: Run Sequential and Concurrent Fetching
async def run_q11() -> None:
    await sequential_fetch()
    await concurrent_fetch()


# Q12: Process Order Asynchronously
async def process_order(order_id: int) -> str:
    print(f"Processing Order {order_id}...")

    await asyncio.sleep(5)

    return f"Order {order_id} processed successfully!"


# Q12: Handle Order Processing Timeout
async def run_q12() -> None:
    try:
        result = await asyncio.wait_for(
            process_order(101),
            timeout=3
        )

        print(result)

    except asyncio.TimeoutError:
        print("Order processing took too long!")
