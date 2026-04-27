from sqlalchemy import create_all_engines, create_engine, inspect
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost/qagent")

engine = create_engine(
    DATABASE_URL, 
    pool_size=10, 
    max_overflow=20,
    connect_args={"connect_timeout": 10} if "oracle" in DATABASE_URL else {}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db_metadata(table_name: str):
    inspector = inspect(engine)
    columns = inspector.get_columns(table_name)
    fks = inspector.get_foreign_keys(table_name)
    return {
        "columns": [c['name'] for c in columns],
        "foreign_keys": fks
    }