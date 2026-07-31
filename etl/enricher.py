def enrich_data(
    movements_df,
    suppliers_df,
    warehouses_df
):
    print("\nStarting data enrichment...")

    enriched_movements_df = movements_df.merge(
        suppliers_df[
            [
                "supplier_id",
                "supplier_name",
                "contact_email",
                "country"
            ]
        ],
        on="supplier_id",
        how="left"
    )

    enriched_movements_df = enriched_movements_df.merge(
        warehouses_df[
            [
                "warehouse_id",
                "warehouse_name",
                "location"
            ]
        ],
        on="warehouse_id",
        how="left"
    )

    incoming_movements_df = enriched_movements_df[
        enriched_movements_df["incoming_quantity"] > 0
    ].copy()

    supplier_metrics_df = (
        incoming_movements_df.groupby(
            [
                "supplier_id",
                "supplier_name",
                "country"
            ],
            as_index=False,
            dropna=False
        )
        .agg(
            average_inventory=(
                "incoming_quantity",
                "mean"
            ),
            total_quantity_supplied=(
                "incoming_quantity",
                "sum"
            ),
            total_supply_value=(
                "movement_value",
                "sum"
            ),
            movement_count=(
                "movement_id",
                "count"
            )
        )
    )

    enriched_movements_df.to_csv(
        "output/enriched_inventory_movements.csv",
        index=False
    )

    supplier_metrics_df.to_csv(
        "output/supplier_metrics.csv",
        index=False
    )

    print("Data enrichment completed")

    return enriched_movements_df, supplier_metrics_df