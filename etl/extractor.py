import pandas as pd


def extract_data(
    suppliers_file,
    warehouses_file,
    movements_file
):
    print("\nStarting data extraction...")

    suppliers_df = pd.read_csv(suppliers_file)
    warehouses_df = pd.read_csv(warehouses_file)
    movements_df = pd.read_csv(movements_file)

    print("Suppliers extracted:", len(suppliers_df))
    print("Warehouses extracted:", len(warehouses_df))
    print("Movements extracted:", len(movements_df))

    return suppliers_df, warehouses_df, movements_df