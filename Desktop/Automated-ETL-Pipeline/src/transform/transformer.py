
import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DIR = BASE_DIR / "data" / "raw"

PROCESSED_DIR = BASE_DIR / "data" / "processed"


REQUIRED_COLUMNS = [
    "order_id",
    "order_date",
    "customer_id",
    "product",
    "category",
    "region",
    "quantity",
    "unit_price",
    "unit_cost",
    "discount",
    "payment_method"
]


def transform_sales():

    print("Starting data transformation...")

    api_path = RAW_DIR / "api_sales.csv"
    csv_path = RAW_DIR / "csv_sales.csv"

    if not api_path.exists():
        raise FileNotFoundError(api_path)

    if not csv_path.exists():
        raise FileNotFoundError(csv_path)

    api_df = pd.read_csv(api_path)

    csv_df = pd.read_csv(csv_path)

    # Combine both sources
    df = pd.concat(
        [api_df, csv_df],
        ignore_index=True
    )

    print(f"Combined rows: {len(df)}")

    # Normalize column names
    df.columns = (
        df.columns.str.strip().str.lower()
    )

    # Validate required columns
    missing_columns = (
        set(REQUIRED_COLUMNS) - set(df.columns)
    )

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # Remove duplicate orders
    df = df.drop_duplicates(
        subset=["order_id"],
        keep="first"
    )

    # Convert dates
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        errors="coerce"
    )

    # Convert numerical columns
    numeric_columns = [
        "quantity",
        "unit_price",
        "unit_cost",
        "discount"
    ]

    for column in numeric_columns:

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Remove invalid dates
    df = df.dropna(subset=["order_date"])

    # Remove invalid quantities and prices
    df = df[
        (df["quantity"] > 0)
        & (df["unit_price"] >= 0)
        & (df["unit_cost"] >= 0)
    ]

    # Handle missing values
    df["region"] = (
        df["region"]
        .fillna("Unknown")
    )

    df["discount"] = (
        df["discount"]
        .fillna(0)
    )

    df["payment_method"] = (
        df["payment_method"]
        .fillna("Unknown")
    )

    # Validate discount range
    df = df[
        (df["discount"] >= 0)
        & (df["discount"] <= 1)
    ]

    # Calculate business metrics
    df["gross_sales"] = (
        df["quantity"] * df["unit_price"]
    )

    df["discount_amount"] = (
        df["gross_sales"] * df["discount"]
    )

    df["revenue"] = (
        df["gross_sales"] - df["discount_amount"]
    )

    df["total_cost"] = (
        df["quantity"] * df["unit_cost"]
    )

    df["profit"] = (
        df["revenue"] - df["total_cost"]
    )

    df["profit_margin_pct"] = (
        df["profit"]
        .div(df["revenue"].where(df["revenue"] != 0))
        .mul(100)
        .fillna(0)
    )

    # Round calculated values
    calculated_columns = [
        "gross_sales",
        "discount_amount",
        "revenue",
        "total_cost",
        "profit",
        "profit_margin_pct"
    ]

    df[calculated_columns] = (
        df[calculated_columns].round(2)
    )

    # Add ETL timestamp
    df["etl_loaded_at"] = pd.Timestamp.now(
        tz="UTC"
    )

    # Save processed dataset
    PROCESSED_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    output_path = (
        PROCESSED_DIR / "sales_clean.csv"
    )

    df.to_csv(output_path, index=False)

    print("Transformation completed!")
    print(f"Final rows: {len(df)}")
    print(f"Saved to: {output_path}")

    return df
