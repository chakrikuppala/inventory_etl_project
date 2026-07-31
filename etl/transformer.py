import numpy as np


def transform_data(movements_df):
    print("\nStarting data transformation...")

    movements_df = movements_df.sort_values(
        by=[
            "product_id",
            "warehouse_id",
            "movement_timestamp"
        ]
    ).reset_index(drop=True)

    movements_df["movement_type"] = np.where(
        movements_df["quantity"] < 0,
        "OUT",
        "IN"
    )

    movements_df["incoming_quantity"] = (
        movements_df["quantity"].clip(lower=0)
    )

    movements_df["outgoing_quantity"] = (
        movements_df["quantity"]
        .clip(upper=0)
        .abs()
    )

    movements_df["movement_value"] = (
        movements_df["quantity"].abs()
        * movements_df["unit_cost"]
    )

    inventory_metrics_df = (
        movements_df.groupby(
            [
                "product_id",
                "warehouse_id"
            ],
            as_index=False
        )
        .agg(
            current_stock=(
                "quantity",
                "sum"
            ),
            total_incoming=(
                "incoming_quantity",
                "sum"
            ),
            total_outgoing=(
                "outgoing_quantity",
                "sum"
            ),
            average_unit_cost=(
                "unit_cost",
                "mean"
            ),
            movement_count=(
                "movement_id",
                "count"
            ),
            last_movement_timestamp=(
                "movement_timestamp",
                "max"
            )
        )
    )

    inventory_metrics_df[
        "negative_inventory_flag"
    ] = (
        inventory_metrics_df["current_stock"] < 0
    )

    movements_df.to_csv(
        "output/clean_inventory_movements.csv",
        index=False
    )

    print("Data transformation completed")

    return movements_df, inventory_metrics_df