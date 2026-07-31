from pathlib import Path

import pandas as pd


def validate_data(
    suppliers_df,
    warehouses_df,
    movements_df
):
    print("\nStarting data validation...")

    Path("output").mkdir(
        parents=True,
        exist_ok=True
    )

    supplier_columns = [
        "supplier_id",
        "supplier_name",
        "contact_email",
        "country"
    ]

    warehouse_columns = [
        "warehouse_id",
        "warehouse_name",
        "location"
    ]

    movement_columns = [
        "movement_id",
        "product_id",
        "warehouse_id",
        "supplier_id",
        "quantity",
        "unit_cost",
        "movement_timestamp"
    ]

    missing_supplier_columns = [
        column
        for column in supplier_columns
        if column not in suppliers_df.columns
    ]

    missing_warehouse_columns = [
        column
        for column in warehouse_columns
        if column not in warehouses_df.columns
    ]

    missing_movement_columns = [
        column
        for column in movement_columns
        if column not in movements_df.columns
    ]

    if missing_supplier_columns:
        raise ValueError(
            f"Missing supplier columns: "
            f"{missing_supplier_columns}"
        )

    if missing_warehouse_columns:
        raise ValueError(
            f"Missing warehouse columns: "
            f"{missing_warehouse_columns}"
        )

    if missing_movement_columns:
        raise ValueError(
            f"Missing movement columns: "
            f"{missing_movement_columns}"
        )

    duplicate_suppliers = suppliers_df.duplicated(
        subset=["supplier_id"]
    ).sum()

    duplicate_warehouses = warehouses_df.duplicated(
        subset=["warehouse_id"]
    ).sum()

    duplicate_movements = movements_df.duplicated(
        subset=["movement_id"]
    ).sum()

    suppliers_df = suppliers_df.drop_duplicates(
        subset=["supplier_id"],
        keep="first"
    ).copy()

    warehouses_df = warehouses_df.drop_duplicates(
        subset=["warehouse_id"],
        keep="first"
    ).copy()

    movements_df = movements_df.drop_duplicates(
        subset=["movement_id"],
        keep="first"
    ).copy()

    movement_numeric_columns = [
        "movement_id",
        "warehouse_id",
        "supplier_id",
        "quantity",
        "unit_cost"
    ]

    for column in movement_numeric_columns:
        movements_df[column] = pd.to_numeric(
            movements_df[column],
            errors="coerce"
        )

    suppliers_df["supplier_id"] = pd.to_numeric(
        suppliers_df["supplier_id"],
        errors="coerce"
    )

    warehouses_df["warehouse_id"] = pd.to_numeric(
        warehouses_df["warehouse_id"],
        errors="coerce"
    )

    suppliers_df["supplier_name"] = (
        suppliers_df["supplier_name"]
        .astype("string")
        .str.strip()
    )

    warehouses_df["warehouse_name"] = (
        warehouses_df["warehouse_name"]
        .astype("string")
        .str.strip()
    )

    movements_df["product_id"] = (
        movements_df["product_id"]
        .astype("string")
        .str.strip()
        .replace("", pd.NA)
    )

    movements_df["movement_timestamp"] = pd.to_datetime(
        movements_df["movement_timestamp"],
        errors="coerce"
    )

    missing_supplier_ids = (
        suppliers_df["supplier_id"].isna().sum()
    )

    missing_warehouse_ids = (
        warehouses_df["warehouse_id"].isna().sum()
    )

    missing_movement_ids = (
        movements_df["movement_id"].isna().sum()
    )

    missing_product_ids = (
        movements_df["product_id"].isna().sum()
    )

    missing_quantities = (
        movements_df["quantity"].isna().sum()
    )

    missing_unit_costs = (
        movements_df["unit_cost"].isna().sum()
    )

    invalid_timestamps = (
        movements_df["movement_timestamp"].isna().sum()
    )

    negative_quantities = (
        movements_df["quantity"] < 0
    ).sum()

    corrupt_condition = (
        movements_df["movement_id"].isna()
        | movements_df["product_id"].isna()
        | movements_df["warehouse_id"].isna()
        | movements_df["supplier_id"].isna()
        | movements_df["quantity"].isna()
        | movements_df["unit_cost"].isna()
        | movements_df["movement_timestamp"].isna()
    )

    corrupt_rows_df = movements_df[
        corrupt_condition
    ].copy()

    if not corrupt_rows_df.empty:
        corrupt_rows_df.to_csv(
            "output/corrupt_rows.csv",
            index=False
        )

    movements_df = movements_df[
        ~corrupt_condition
    ].copy()

    suppliers_df = suppliers_df.dropna(
        subset=[
            "supplier_id",
            "supplier_name"
        ]
    ).copy()

    warehouses_df = warehouses_df.dropna(
        subset=[
            "warehouse_id",
            "warehouse_name"
        ]
    ).copy()

    suppliers_df["supplier_id"] = (
        suppliers_df["supplier_id"].astype(int)
    )

    warehouses_df["warehouse_id"] = (
        warehouses_df["warehouse_id"].astype(int)
    )

    movements_df["movement_id"] = (
        movements_df["movement_id"].astype(int)
    )

    movements_df["supplier_id"] = (
        movements_df["supplier_id"].astype(int)
    )

    movements_df["warehouse_id"] = (
        movements_df["warehouse_id"].astype(int)
    )

    orphan_condition = (
        ~movements_df["supplier_id"].isin(
            suppliers_df["supplier_id"]
        )
        |
        ~movements_df["warehouse_id"].isin(
            warehouses_df["warehouse_id"]
        )
    )

    orphan_movements_df = movements_df[
        orphan_condition
    ].copy()

    if not orphan_movements_df.empty:
        orphan_movements_df.to_csv(
            "output/orphan_movements.csv",
            index=False
        )

    movements_df = movements_df[
        ~orphan_condition
    ].copy()

    validation_summary = {
        "duplicate_suppliers":
            int(duplicate_suppliers),

        "duplicate_warehouses":
            int(duplicate_warehouses),

        "duplicate_movements":
            int(duplicate_movements),

        "missing_supplier_ids":
            int(missing_supplier_ids),

        "missing_warehouse_ids":
            int(missing_warehouse_ids),

        "missing_movement_ids":
            int(missing_movement_ids),

        "missing_product_ids":
            int(missing_product_ids),

        "missing_quantities":
            int(missing_quantities),

        "missing_unit_costs":
            int(missing_unit_costs),

        "invalid_timestamps":
            int(invalid_timestamps),

        "negative_quantities":
            int(negative_quantities),

        "corrupt_rows":
            len(corrupt_rows_df),

        "orphan_movements":
            len(orphan_movements_df),

        "valid_supplier_rows":
            len(suppliers_df),

        "valid_warehouse_rows":
            len(warehouses_df),

        "valid_movement_rows":
            len(movements_df)
    }

    print("Data validation completed")

    return (
        suppliers_df,
        warehouses_df,
        movements_df,
        validation_summary
    )