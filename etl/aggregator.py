import numpy as np


def aggregate_data(
    movements_df,
    inventory_metrics_df,
    low_stock_threshold,
    overstock_threshold
):
    print("\nStarting time-based aggregation...")

    movements_df["movement_date"] = (
        movements_df["movement_timestamp"].dt.date
    )

    movements_df["movement_week"] = (
        movements_df["movement_timestamp"]
        .dt.to_period("W")
        .astype(str)
    )

    movements_df["movement_month"] = (
        movements_df["movement_timestamp"]
        .dt.to_period("M")
        .astype(str)
    )

    daily_metrics_df = (
        movements_df.groupby(
            [
                "movement_date",
                "product_id",
                "warehouse_id"
            ],
            as_index=False
        )
        .agg(
            daily_net_quantity=(
                "quantity",
                "sum"
            ),
            daily_incoming_quantity=(
                "incoming_quantity",
                "sum"
            ),
            daily_outgoing_quantity=(
                "outgoing_quantity",
                "sum"
            ),
            daily_movement_value=(
                "movement_value",
                "sum"
            ),
            daily_movement_count=(
                "movement_id",
                "count"
            )
        )
    )

    weekly_metrics_df = (
        movements_df.groupby(
            [
                "movement_week",
                "product_id",
                "warehouse_id"
            ],
            as_index=False
        )
        .agg(
            weekly_net_quantity=(
                "quantity",
                "sum"
            ),
            weekly_incoming_quantity=(
                "incoming_quantity",
                "sum"
            ),
            weekly_outgoing_quantity=(
                "outgoing_quantity",
                "sum"
            ),
            weekly_movement_value=(
                "movement_value",
                "sum"
            ),
            weekly_movement_count=(
                "movement_id",
                "count"
            )
        )
    )

    monthly_metrics_df = (
        movements_df.groupby(
            [
                "movement_month",
                "product_id",
                "warehouse_id"
            ],
            as_index=False
        )
        .agg(
            monthly_net_quantity=(
                "quantity",
                "sum"
            ),
            monthly_incoming_quantity=(
                "incoming_quantity",
                "sum"
            ),
            monthly_outgoing_quantity=(
                "outgoing_quantity",
                "sum"
            ),
            monthly_movement_value=(
                "movement_value",
                "sum"
            ),
            monthly_movement_count=(
                "movement_id",
                "count"
            )
        )
    )

    ending_inventory = (
        inventory_metrics_df[
            "current_stock"
        ].clip(lower=0)
    )

    inventory_metrics_df[
        "average_inventory"
    ] = (
        inventory_metrics_df["total_incoming"]
        + ending_inventory
    ) / 2

    safe_average_inventory = (
        inventory_metrics_df[
            "average_inventory"
        ].replace(0, np.nan)
    )

    inventory_metrics_df["turnover_rate"] = (
        inventory_metrics_df["total_outgoing"]
        / safe_average_inventory
    ).fillna(0)

    inventory_metrics_df["low_stock_flag"] = (
        inventory_metrics_df["current_stock"]
        < low_stock_threshold
    )

    inventory_metrics_df["overstock_flag"] = (
        inventory_metrics_df["current_stock"]
        > overstock_threshold
    )

    inventory_metrics_df[
        "rapid_depletion_flag"
    ] = (
        (
            inventory_metrics_df["total_outgoing"]
            > inventory_metrics_df["total_incoming"]
        )
        &
        (
            inventory_metrics_df["current_stock"]
            < low_stock_threshold
        )
    )

    daily_metrics_df.to_csv(
        "output/daily_inventory_metrics.csv",
        index=False
    )

    weekly_metrics_df.to_csv(
        "output/weekly_inventory_metrics.csv",
        index=False
    )

    monthly_metrics_df.to_csv(
        "output/monthly_inventory_metrics.csv",
        index=False
    )

    inventory_metrics_df.to_csv(
        "output/inventory_metrics.csv",
        index=False
    )

    print("Time-based aggregation completed")

    return (
        movements_df,
        inventory_metrics_df,
        daily_metrics_df,
        weekly_metrics_df,
        monthly_metrics_df
    )