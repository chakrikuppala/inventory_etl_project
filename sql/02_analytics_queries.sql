
-- ===========================================================
-- Query 1
-- Current Stock by Product and Warehouse
-- ===========================================================

SELECT
    product_id,
    warehouse_id,
    current_stock
FROM inventory_metrics
ORDER BY product_id, warehouse_id;



-- ===========================================================
-- Query 2
-- Products with Negative Inventory
-- ===========================================================

SELECT
    product_id,
    warehouse_id,
    current_stock
FROM inventory_metrics
WHERE negative_inventory_flag = TRUE
ORDER BY current_stock;



-- ===========================================================
-- Query 3
-- Low Stock Products
-- ===========================================================

SELECT
    product_id,
    warehouse_id,
    current_stock
FROM inventory_metrics
WHERE low_stock_flag = TRUE
ORDER BY current_stock;



-- ===========================================================
-- Query 4
-- Overstocked Products
-- ===========================================================

SELECT
    product_id,
    warehouse_id,
    current_stock
FROM inventory_metrics
WHERE overstock_flag = TRUE
ORDER BY current_stock DESC;



-- ===========================================================
-- Query 5
-- Inventory Turnover Report
-- ===========================================================

SELECT
    product_id,
    warehouse_id,
    total_incoming,
    total_outgoing,
    current_stock,
    turnover_rate
FROM inventory_metrics
ORDER BY turnover_rate DESC;



-- ===========================================================
-- Query 6
-- Top Suppliers by Total Quantity Supplied
-- ===========================================================

SELECT
    supplier_id,
    supplier_name,
    country,
    total_quantity_supplied
FROM supplier_metrics
ORDER BY total_quantity_supplied DESC
LIMIT 10;



-- ===========================================================
-- Query 7
-- Total Inventory Value by Warehouse
-- ===========================================================

SELECT
    w.warehouse_id,
    w.warehouse_name,
    w.location,
    ROUND(
        SUM(im.current_stock * im.average_unit_cost),
        2
    ) AS inventory_value
FROM inventory_metrics im
JOIN warehouses w
    ON im.warehouse_id = w.warehouse_id
GROUP BY
    w.warehouse_id,
    w.warehouse_name,
    w.location
ORDER BY inventory_value DESC;



-- ===========================================================
-- Query 8
-- Daily Inventory Movement Summary
-- ===========================================================

SELECT
    movement_date,
    SUM(daily_incoming_quantity) AS total_incoming,
    SUM(daily_outgoing_quantity) AS total_outgoing,
    SUM(daily_net_quantity) AS net_quantity,
    SUM(daily_movement_value) AS movement_value
FROM daily_inventory_metrics
GROUP BY movement_date
ORDER BY movement_date;



-- ===========================================================
-- Query 9
-- Warehouse with Highest Number of Inventory Movements
-- ===========================================================

SELECT
    w.warehouse_id,
    w.warehouse_name,
    COUNT(im.movement_id) AS movement_count
FROM warehouses w
JOIN inventory_movements im
    ON w.warehouse_id = im.warehouse_id
GROUP BY
    w.warehouse_id,
    w.warehouse_name
ORDER BY movement_count DESC;



-- ===========================================================
-- Query 10
-- ETL Audit History
-- ===========================================================

SELECT
    audit_id,
    run_timestamp,
    status,
    supplier_rows,
    warehouse_rows,
    movement_rows,
    corrupt_rows,
    orphan_movements,
    duplicate_movements,
    message
FROM etl_audit
ORDER BY run_timestamp DESC;