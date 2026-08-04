from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker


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

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)