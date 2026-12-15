
import pandas as pd
from pathlib import Path
import shutil


BASE_DIR = Path(__file__).resolve().parents[2]

SOURCE_PATH = (
    BASE_DIR / "data" / "source" / "local_sales.csv"
)

RAW_DIR = BASE_DIR / "data" / "raw"


def extract_csv_sales():

    print("Extracting local CSV data...")

    if not SOURCE_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {SOURCE_PATH}"
        )

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    output_path = RAW_DIR / "csv_sales.csv"

    shutil.copy2(SOURCE_PATH, output_path)

    df = pd.read_csv(output_path)

    print("CSV extraction completed!")
    print(f"Extracted records: {len(df)}")

    return df
