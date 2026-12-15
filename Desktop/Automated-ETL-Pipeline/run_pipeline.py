
from src.extract.api_extractor import extract_api_sales
from src.extract.csv_extractor import extract_csv_sales
from src.transform.transformer import transform_sales
from src.load.database_loader import load_sales


def main():

    print("=" * 50)
    print("AUTOMATED ETL PIPELINE STARTED")
    print("=" * 50)

    try:

        print("\nSTEP 1: EXTRACT API DATA")
        extract_api_sales()

        print("\nSTEP 2: EXTRACT CSV DATA")
        extract_csv_sales()

        print("\nSTEP 3: TRANSFORM DATA")
        transformed_df = transform_sales()

        print("\nSTEP 4: LOAD DATABASE")
        loaded_rows = load_sales()

        print("\n" + "=" * 50)
        print("ETL PIPELINE COMPLETED SUCCESSFULLY!")
        print("=" * 50)

        print(f"Processed rows: {len(transformed_df)}")
        print(f"Loaded rows: {loaded_rows}")

    except Exception as error:

        print("\nETL PIPELINE FAILED!")

        print(f"Error: {error}")

        raise


if __name__ == "__main__":
    main()
