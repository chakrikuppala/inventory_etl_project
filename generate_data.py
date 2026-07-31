import random
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
from faker import Faker


fake = Faker()

random.seed(42)
np.random.seed(42)
Faker.seed(42)

data_folder = Path("data")
data_folder.mkdir(exist_ok=True)


def generate_suppliers():
    suppliers = []

    for i in range(1, 101):
        suppliers.append(
            {
                "supplier_id": (
                    i
                    if random.random() > 0.03
                    else random.randint(1, 10)
                ),
                "supplier_name": fake.company(),
                "contact_email": fake.email(),
                "country": fake.country_code(),
            }
        )

    suppliers_df = pd.DataFrame(suppliers)

    suppliers_df.to_csv(
        data_folder / "suppliers.csv",
        index=False,
    )

    print("suppliers.csv created")


def generate_warehouses():
    warehouses = []

    for i in range(1, 21):
        warehouses.append(
            {
                "warehouse_id": (
                    i
                    if random.random() > 0.02
                    else random.randint(1, 5)
                ),
                "warehouse_name": f"WH_{i}",
                "location": fake.city(),
            }
        )

    warehouses_df = pd.DataFrame(warehouses)

    warehouses_df.to_csv(
        data_folder / "warehouses.csv",
        index=False,
    )

    print("warehouses.csv created")


def generate_movements():
    products = [f"P{i}" for i in range(1, 201)]

    movements = []

    for i in range(1, 10001):
        product_id = random.choice(products)

        warehouse_id = random.randint(1, 25)

        supplier_id = random.randint(1, 110)

        quantity = random.randint(-50, 200)

        if random.random() < 0.05:
            quantity = None

        timestamp = datetime.now() - timedelta(
            days=random.randint(0, 365),
            hours=random.randint(0, 23),
        )

        if random.random() < 0.05:
            timestamp = "invalid_timestamp"

        movements.append(
            {
                "movement_id": (
                    i
                    if random.random() > 0.03
                    else random.randint(1, 200)
                ),
                "product_id": product_id,
                "warehouse_id": warehouse_id,
                "supplier_id": supplier_id,
                "quantity": quantity,
                "unit_cost": (
                    round(random.uniform(5, 500), 2)
                    if random.random() > 0.05
                    else None
                ),
                "movement_timestamp": timestamp,
            }
        )

    movements_df = pd.DataFrame(movements)

    movements_df.to_csv(
        data_folder / "inventory_movements.csv",
        index=False,
    )

    print("inventory_movements.csv created")


def main():
    generate_suppliers()
    generate_warehouses()
    generate_movements()

    print("All sample CSV files generated successfully")


if __name__ == "__main__":
    main()