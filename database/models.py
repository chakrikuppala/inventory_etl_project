from datetime import datetime

from sqlalchemy import (
    Boolean,
    Column,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text
)
from sqlalchemy.orm import declarative_base


Base = declarative_base()


# =====================================================
# SUPPLIERS TABLE
# =====================================================

class Supplier(Base):
    __tablename__ = "suppliers"

    supplier_id = Column(
        Integer,
        primary_key=True
    )

    supplier_name = Column(
        String(150),
        nullable=False
    )

    contact_email = Column(
        String(150)
    )

    country = Column(
        String(100)
    )


# =====================================================
# WAREHOUSES TABLE
# =====================================================

class Warehouse(Base):
    __tablename__ = "warehouses"

    warehouse_id = Column(
        Integer,
        primary_key=True
    )

    warehouse_name = Column(
        String(150),
        nullable=False
    )

    location = Column(
        String(150)
    )


# =====================================================
# INVENTORY MOVEMENTS TABLE
# =====================================================

class InventoryMovement(Base):
    __tablename__ = "inventory_movements"

    movement_id = Column(
        Integer,
        primary_key=True
    )

    product_id = Column(
        String(100),
        nullable=False
    )

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.warehouse_id"),
        nullable=False
    )

    supplier_id = Column(
        Integer,
        ForeignKey("suppliers.supplier_id"),
        nullable=False
    )

    quantity = Column(
        Numeric(12, 2),
        nullable=False
    )

    unit_cost = Column(
        Numeric(12, 2),
        nullable=False
    )

    movement_timestamp = Column(
        DateTime,
        nullable=False
    )

    movement_type = Column(
        String(10)
    )

    incoming_quantity = Column(
        Numeric(12, 2)
    )

    outgoing_quantity = Column(
        Numeric(12, 2)
    )

    movement_value = Column(
        Numeric(14, 2)
    )


# =====================================================
# INVENTORY METRICS TABLE
# =====================================================

class InventoryMetric(Base):
    __tablename__ = "inventory_metrics"

    product_id = Column(
        String(100),
        primary_key=True
    )

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.warehouse_id"),
        primary_key=True
    )

    current_stock = Column(
        Numeric(14, 2)
    )

    total_incoming = Column(
        Numeric(14, 2)
    )

    total_outgoing = Column(
        Numeric(14, 2)
    )

    average_unit_cost = Column(
        Numeric(12, 2)
    )

    movement_count = Column(
        Integer
    )

    last_movement_timestamp = Column(
        DateTime
    )

    negative_inventory_flag = Column(
        Boolean
    )

    average_inventory = Column(
        Numeric(14, 2)
    )

    turnover_rate = Column(
        Numeric(14, 4)
    )

    low_stock_flag = Column(
        Boolean
    )

    overstock_flag = Column(
        Boolean
    )

    rapid_depletion_flag = Column(
        Boolean
    )


# =====================================================
# DAILY INVENTORY METRICS TABLE
# =====================================================

class DailyInventoryMetric(Base):
    __tablename__ = "daily_inventory_metrics"

    movement_date = Column(
        Date,
        primary_key=True
    )

    product_id = Column(
        String(100),
        primary_key=True
    )

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.warehouse_id"),
        primary_key=True
    )

    daily_net_quantity = Column(
        Numeric(14, 2)
    )

    daily_incoming_quantity = Column(
        Numeric(14, 2)
    )

    daily_outgoing_quantity = Column(
        Numeric(14, 2)
    )

    daily_movement_value = Column(
        Numeric(14, 2)
    )

    daily_movement_count = Column(
        Integer
    )


# =====================================================
# WEEKLY INVENTORY METRICS TABLE
# =====================================================

class WeeklyInventoryMetric(Base):
    __tablename__ = "weekly_inventory_metrics"

    movement_week = Column(
        String(30),
        primary_key=True
    )

    product_id = Column(
        String(100),
        primary_key=True
    )

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.warehouse_id"),
        primary_key=True
    )

    weekly_net_quantity = Column(
        Numeric(14, 2)
    )

    weekly_incoming_quantity = Column(
        Numeric(14, 2)
    )

    weekly_outgoing_quantity = Column(
        Numeric(14, 2)
    )

    weekly_movement_value = Column(
        Numeric(14, 2)
    )

    weekly_movement_count = Column(
        Integer
    )


# =====================================================
# MONTHLY INVENTORY METRICS TABLE
# =====================================================

class MonthlyInventoryMetric(Base):
    __tablename__ = "monthly_inventory_metrics"

    movement_month = Column(
        String(20),
        primary_key=True
    )

    product_id = Column(
        String(100),
        primary_key=True
    )

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.warehouse_id"),
        primary_key=True
    )

    monthly_net_quantity = Column(
        Numeric(14, 2)
    )

    monthly_incoming_quantity = Column(
        Numeric(14, 2)
    )

    monthly_outgoing_quantity = Column(
        Numeric(14, 2)
    )

    monthly_movement_value = Column(
        Numeric(14, 2)
    )

    monthly_movement_count = Column(
        Integer
    )


# =====================================================
# SUPPLIER METRICS TABLE
# =====================================================

class SupplierMetric(Base):
    __tablename__ = "supplier_metrics"

    supplier_id = Column(
        Integer,
        ForeignKey("suppliers.supplier_id"),
        primary_key=True
    )

    supplier_name = Column(
        String(150)
    )

    country = Column(
        String(100)
    )

    average_inventory = Column(
        Numeric(14, 2)
    )

    total_quantity_supplied = Column(
        Numeric(14, 2)
    )

    total_supply_value = Column(
        Numeric(14, 2)
    )

    movement_count = Column(
        Integer
    )


# =====================================================
# ETL AUDIT TABLE
# =====================================================

class ETLAudit(Base):
    __tablename__ = "etl_audit"

    audit_id = Column(
        Integer,
        primary_key=True,
        autoincrement=True
    )

    run_timestamp = Column(
        DateTime,
        default=datetime.now,
        nullable=False
    )

    status = Column(
        String(30),
        nullable=False
    )

    supplier_rows = Column(
        Integer
    )

    warehouse_rows = Column(
        Integer
    )

    movement_rows = Column(
        Integer
    )

    corrupt_rows = Column(
        Integer
    )

    orphan_movements = Column(
        Integer
    )

    duplicate_movements = Column(
        Integer
    )

    message = Column(
        Text
    )