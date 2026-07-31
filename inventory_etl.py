from sqlalchemy import create_engine
from sqlalchemy.engine import URL

from etl.extractor import extract_data
from etl.validator import validate_data
from etl.transformer import transform_data
from etl.enricher import enrich_data
from etl.aggregator import aggregate_data
from etl.loader import load_data


class InventoryETL:

    def __init__(
        self,
        suppliers_file,
        warehouses_file,
        movements_file,
        low_stock_threshold=50,
        overstock_threshold=500
    ):
        self.suppliers_file = suppliers_file
        self.warehouses_file = warehouses_file
        self.movements_file = movements_file

        self.low_stock_threshold = low_stock_threshold
        self.overstock_threshold = overstock_threshold

        self.suppliers_df = None
        self.warehouses_df = None
        self.movements_df = None

        self.inventory_metrics_df = None
        self.daily_metrics_df = None
        self.weekly_metrics_df = None
        self.monthly_metrics_df = None
        self.supplier_metrics_df = None

        self.validation_summary = {}

    def extract(self):
        (
            self.suppliers_df,
            self.warehouses_df,
            self.movements_df
        ) = extract_data(
            self.suppliers_file,
            self.warehouses_file,
            self.movements_file
        )

    def validate(self):
        (
            self.suppliers_df,
            self.warehouses_df,
            self.movements_df,
            self.validation_summary
        ) = validate_data(
            self.suppliers_df,
            self.warehouses_df,
            self.movements_df
        )

    def transform(self):
        (
            self.movements_df,
            self.inventory_metrics_df
        ) = transform_data(
            self.movements_df
        )

    def enrich(self):
        (
            self.movements_df,
            self.supplier_metrics_df
        ) = enrich_data(
            self.movements_df,
            self.suppliers_df,
            self.warehouses_df
        )

    def aggregate_metrics(self):
        (
            self.movements_df,
            self.inventory_metrics_df,
            self.daily_metrics_df,
            self.weekly_metrics_df,
            self.monthly_metrics_df
        ) = aggregate_data(
            self.movements_df,
            self.inventory_metrics_df,
            self.low_stock_threshold,
            self.overstock_threshold
        )

    def load(self, db_connection):
        load_data(
            db_connection,
            self.suppliers_df,
            self.warehouses_df,
            self.movements_df,
            self.inventory_metrics_df,
            self.daily_metrics_df,
            self.weekly_metrics_df,
            self.monthly_metrics_df,
            self.supplier_metrics_df,
            self.validation_summary
        )

    def run(self, db_connection):
        print("\nInventory ETL pipeline started")

        self.extract()
        self.validate()
        self.transform()
        self.enrich()
        self.aggregate_metrics()
        self.load(db_connection)

        print("\nInventory ETL pipeline completed")


if __name__ == "__main__":

    database_url = URL.create(
        drivername="postgresql+psycopg2",
        username="postgres",
        password="Chakri",
        host="localhost",
        port=5432,
        database="ETL_demo"
    )

    engine = create_engine(
        database_url,
        pool_pre_ping=True
    )

    etl = InventoryETL(
        suppliers_file="data/suppliers.csv",
        warehouses_file="data/warehouses.csv",
        movements_file="data/inventory_movements.csv"
    )

    etl.run(engine)