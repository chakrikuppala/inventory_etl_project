-- ============================================
-- Drop old tables
-- ============================================

DROP TABLE IF EXISTS etl_audit;
DROP TABLE IF EXISTS supplier_metrics;
DROP TABLE IF EXISTS monthly_inventory_metrics;
DROP TABLE IF EXISTS weekly_inventory_metrics;
DROP TABLE IF EXISTS daily_inventory_metrics;
DROP TABLE IF EXISTS inventory_metrics;
DROP TABLE IF EXISTS inventory_movements;
DROP TABLE IF EXISTS warehouses;
DROP TABLE IF EXISTS suppliers;


-- ============================================
-- Suppliers table
-- ============================================

CREATE TABLE suppliers (
    supplier_id INTEGER PRIMARY KEY,
    supplier_name VARCHAR(150) NOT NULL,
    contact_email VARCHAR(150),
    country VARCHAR(100)
);


-- ============================================
-- Warehouses table
-- ============================================

CREATE TABLE warehouses (
    warehouse_id INTEGER PRIMARY KEY,
    warehouse_name VARCHAR(150) NOT NULL,
    location VARCHAR(150)
);


-- ============================================
-- Inventory movements table
-- ============================================

CREATE TABLE inventory_movements (
    movement_id INTEGER PRIMARY KEY,
    product_id VARCHAR(100) NOT NULL,
    warehouse_id INTEGER NOT NULL,
    supplier_id INTEGER NOT NULL,
    quantity NUMERIC(12, 2) NOT NULL,
    unit_cost NUMERIC(12, 2) NOT NULL,
    movement_timestamp TIMESTAMP NOT NULL,
    movement_type VARCHAR(10),
    incoming_quantity NUMERIC(12, 2),
    outgoing_quantity NUMERIC(12, 2),
    movement_value NUMERIC(14, 2),

    CONSTRAINT fk_movement_warehouse
        FOREIGN KEY (warehouse_id)
        REFERENCES warehouses(warehouse_id),

    CONSTRAINT fk_movement_supplier
        FOREIGN KEY (supplier_id)
        REFERENCES suppliers(supplier_id)
);


-- ============================================
-- Current inventory metrics table
-- ============================================

CREATE TABLE inventory_metrics (
    product_id VARCHAR(100) NOT NULL,
    warehouse_id INTEGER NOT NULL,
    current_stock NUMERIC(14, 2),
    total_incoming NUMERIC(14, 2),
    total_outgoing NUMERIC(14, 2),
    average_unit_cost NUMERIC(12, 2),
    movement_count INTEGER,
    last_movement_timestamp TIMESTAMP,
    negative_inventory_flag BOOLEAN,
    average_inventory NUMERIC(14, 2),
    turnover_rate NUMERIC(14, 4),
    low_stock_flag BOOLEAN,
    overstock_flag BOOLEAN,
    rapid_depletion_flag BOOLEAN,

    PRIMARY KEY (product_id, warehouse_id),

    CONSTRAINT fk_inventory_metrics_warehouse
        FOREIGN KEY (warehouse_id)
        REFERENCES warehouses(warehouse_id)
);


-- ============================================
-- Daily inventory metrics table
-- ============================================

CREATE TABLE daily_inventory_metrics (
    movement_date DATE NOT NULL,
    product_id VARCHAR(100) NOT NULL,
    warehouse_id INTEGER NOT NULL,
    daily_net_quantity NUMERIC(14, 2),
    daily_incoming_quantity NUMERIC(14, 2),
    daily_outgoing_quantity NUMERIC(14, 2),
    daily_movement_value NUMERIC(14, 2),
    daily_movement_count INTEGER,

    PRIMARY KEY (
        movement_date,
        product_id,
        warehouse_id
    )
);


-- ============================================
-- Weekly inventory metrics table
-- ============================================

CREATE TABLE weekly_inventory_metrics (
    movement_week VARCHAR(30) NOT NULL,
    product_id VARCHAR(100) NOT NULL,
    warehouse_id INTEGER NOT NULL,
    weekly_net_quantity NUMERIC(14, 2),
    weekly_incoming_quantity NUMERIC(14, 2),
    weekly_outgoing_quantity NUMERIC(14, 2),
    weekly_movement_value NUMERIC(14, 2),
    weekly_movement_count INTEGER,

    PRIMARY KEY (
        movement_week,
        product_id,
        warehouse_id
    )
);


-- ============================================
-- Monthly inventory metrics table
-- ============================================

CREATE TABLE monthly_inventory_metrics (
    movement_month VARCHAR(20) NOT NULL,
    product_id VARCHAR(100) NOT NULL,
    warehouse_id INTEGER NOT NULL,
    monthly_net_quantity NUMERIC(14, 2),
    monthly_incoming_quantity NUMERIC(14, 2),
    monthly_outgoing_quantity NUMERIC(14, 2),
    monthly_movement_value NUMERIC(14, 2),
    monthly_movement_count INTEGER,

    PRIMARY KEY (
        movement_month,
        product_id,
        warehouse_id
    )
);


-- ============================================
-- Supplier metrics table
-- ============================================

CREATE TABLE supplier_metrics (
    supplier_id INTEGER PRIMARY KEY,
    supplier_name VARCHAR(150),
    country VARCHAR(100),
    average_inventory NUMERIC(14, 2),
    total_quantity_supplied NUMERIC(14, 2),
    total_supply_value NUMERIC(14, 2),
    movement_count INTEGER,

    CONSTRAINT fk_supplier_metrics_supplier
        FOREIGN KEY (supplier_id)
        REFERENCES suppliers(supplier_id)
);


-- ============================================
-- ETL audit table
-- ============================================

CREATE TABLE etl_audit (
    audit_id SERIAL PRIMARY KEY,
    run_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(30),
    supplier_rows INTEGER,
    warehouse_rows INTEGER,
    movement_rows INTEGER,
    corrupt_rows INTEGER,
    orphan_movements INTEGER,
    duplicate_movements INTEGER,
    message TEXT
);