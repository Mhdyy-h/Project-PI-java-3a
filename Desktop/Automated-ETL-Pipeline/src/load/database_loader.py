
import pandas as pd
import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

PROCESSED_PATH = (
    BASE_DIR / "data" / "processed" / "sales_clean.csv"
)

DATABASE_DIR = BASE_DIR / "database"

DATABASE_PATH = DATABASE_DIR / "sales.db"


def load_sales():

    print("Starting database loading...")

    if not PROCESSED_PATH.exists():
        raise FileNotFoundError(PROCESSED_PATH)

    DATABASE_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    df = pd.read_csv(PROCESSED_PATH)

    with sqlite3.connect(DATABASE_PATH) as connection:

        df.to_sql(
            "sales",
            connection,
            if_exists="replace",
            index=False
        )

        # Create a useful SQL index
        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_sales_region
            ON sales(region)
        """)

        connection.execute("""
            CREATE INDEX IF NOT EXISTS idx_sales_date
            ON sales(order_date)
        """)

        connection.commit()

    print("Database loading completed!")

    print(f"Loaded rows: {len(df)}")

    print(f"Database: {DATABASE_PATH}")

    return len(df)
