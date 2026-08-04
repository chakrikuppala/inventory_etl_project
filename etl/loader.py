from datetime import datetime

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

    try:
        with db_connection.begin() as connection:

            # Clear the old data before loading the fresh ETL output.
            # CASCADE handles tables with foreign-key relationships.
            connection.execute(
                text("""
                    TRUNCATE TABLE
                        etl_audit,
                        supplier_metrics,
                        monthly_inventory_metrics,
                        weekly_inventory_metrics,
                        daily_inventory_metrics,
                        inventory_metrics,
                        inventory_movements,
                        warehouses,
                        suppliers
                    RESTART IDENTITY CASCADE;
                """)
            )

            print("Old database records cleared")

            # Load supplier master data.
            suppliers_df.to_sql(
                name="suppliers",
                con=connection,
                if_exists="append",
                index=False,
                method="multi"
            )

            print("Suppliers loaded")

            # Load warehouse master data.
            warehouses_df.to_sql(
                name="warehouses",
                con=connection,
                if_exists="append",
                index=False,
                method="multi"
            )

            print("Warehouses loaded")

            # Load cleaned inventory movement records.
            movements_df[
                movement_columns
            ].to_sql(
                name="inventory_movements",
                con=connection,
                if_exists="append",
                index=False,
                chunksize=1000,
                method="multi"
            )

            print("Inventory movements loaded")

            # Load current inventory metrics.
            inventory_metrics_df[
                inventory_metric_columns
            ].to_sql(
                name="inventory_metrics",
                con=connection,
                if_exists="append",
                index=False,
                chunksize=1000,
                method="multi"
            )

            print("Inventory metrics loaded")

            # Load daily metrics.
            daily_metrics_df.to_sql(
                name="daily_inventory_metrics",
                con=connection,
                if_exists="append",
                index=False,
                chunksize=1000,
                method="multi"
            )

            print("Daily metrics loaded")

            # Load weekly metrics.
            weekly_metrics_df.to_sql(
                name="weekly_inventory_metrics",
                con=connection,
                if_exists="append",
                index=False,
                chunksize=1000,
                method="multi"
            )

            print("Weekly metrics loaded")

            # Load monthly metrics.
            monthly_metrics_df.to_sql(
                name="monthly_inventory_metrics",
                con=connection,
                if_exists="append",
                index=False,
                chunksize=1000,
                method="multi"
            )

            print("Monthly metrics loaded")

            # Load supplier-level metrics.
            supplier_metrics_df.to_sql(
                name="supplier_metrics",
                con=connection,
                if_exists="append",
                index=False,
                method="multi"
            )

            print("Supplier metrics loaded")

            # Insert the audit record.
            # run_timestamp is passed explicitly because this is raw SQL.
            connection.execute(
                text("""
                    INSERT INTO etl_audit (
                        run_timestamp,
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
                        :run_timestamp,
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
                    "run_timestamp": datetime.now(),
                    "status": "SUCCESS",
                    "supplier_rows": len(suppliers_df),
                    "warehouse_rows": len(warehouses_df),
                    "movement_rows": len(movements_df),
                    "corrupt_rows": validation_summary.get(
                        "corrupt_rows",
                        0
                    ),
                    "orphan_movements": validation_summary.get(
                        "orphan_movements",
                        0
                    ),
                    "duplicate_movements": validation_summary.get(
                        "duplicate_movements",
                        0
                    ),
                    "message": "ETL completed successfully"
                }
            )

            print("ETL audit record loaded")

        print("Data load completed successfully")

    except Exception as error:
        print("Data load failed:", error)
        raise