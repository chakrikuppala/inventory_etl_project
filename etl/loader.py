from sqlalchemy import text


def load_data(
    db_connection,
    suppliers_df,
    warehouses_df,
    movements_df,
    inventory_metrics_df,
    daily_metrics_df,
    weekly_metrics_df,
    monthly_metrics_df,
    supplier_metrics_df,
    validation_summary
):
    print("\nStarting data load...")

    movement_columns = [
        "movement_id",
        "product_id",
        "warehouse_id",
        "supplier_id",
        "quantity",
        "unit_cost",
        "movement_timestamp",
        "movement_type",
        "incoming_quantity",
        "outgoing_quantity",
        "movement_value"
    ]

    inventory_metric_columns = [
        "product_id",
        "warehouse_id",
        "current_stock",
        "total_incoming",
        "total_outgoing",
        "average_unit_cost",
        "movement_count",
        "last_movement_timestamp",
        "negative_inventory_flag",
        "average_inventory",
        "turnover_rate",
        "low_stock_flag",
        "overstock_flag",
        "rapid_depletion_flag"
    ]

    with db_connection.begin() as connection:

        suppliers_df.to_sql(
            "suppliers",
            connection,
            if_exists="append",
            index=False
        )

        warehouses_df.to_sql(
            "warehouses",
            connection,
            if_exists="append",
            index=False
        )

        movements_df[movement_columns].to_sql(
            "inventory_movements",
            connection,
            if_exists="append",
            index=False,
            chunksize=1000
        )

        inventory_metrics_df[
            inventory_metric_columns
        ].to_sql(
            "inventory_metrics",
            connection,
            if_exists="append",
            index=False,
            chunksize=1000
        )

        daily_metrics_df.to_sql(
            "daily_inventory_metrics",
            connection,
            if_exists="append",
            index=False
        )

        weekly_metrics_df.to_sql(
            "weekly_inventory_metrics",
            connection,
            if_exists="append",
            index=False
        )

        monthly_metrics_df.to_sql(
            "monthly_inventory_metrics",
            connection,
            if_exists="append",
            index=False
        )

        supplier_metrics_df.to_sql(
            "supplier_metrics",
            connection,
            if_exists="append",
            index=False
        )

        connection.execute(
            text("""
                INSERT INTO etl_audit (
                    status,
                    supplier_rows,
                    warehouse_rows,
                    movement_rows,
                    corrupt_rows,
                    orphan_movements,
                    duplicate_movements,
                    message
                )
                VALUES (
                    :status,
                    :supplier_rows,
                    :warehouse_rows,
                    :movement_rows,
                    :corrupt_rows,
                    :orphan_movements,
                    :duplicate_movements,
                    :message
                )
            """),
            {
                "status": "SUCCESS",
                "supplier_rows": len(suppliers_df),
                "warehouse_rows": len(warehouses_df),
                "movement_rows": len(movements_df),
                "corrupt_rows":
                    validation_summary.get(
                        "corrupt_rows",
                        0
                    ),
                "orphan_movements":
                    validation_summary.get(
                        "orphan_movements",
                        0
                    ),
                "duplicate_movements":
                    validation_summary.get(
                        "duplicate_movements",
                        0
                    ),
                "message":
                    "ETL completed successfully"
            }
        )

    print("Data load completed successfully")