
import pendulum

from airflow.sdk import dag, task

from src.extract.api_extractor import extract_api_sales
from src.extract.csv_extractor import extract_csv_sales
from src.transform.transformer import transform_sales
from src.load.database_loader import load_sales


@dag(
    dag_id="sales_etl_pipeline",

    description="Automated sales ETL pipeline",

    schedule="0 7 * * *",

    start_date=pendulum.datetime(
        2026, 1, 1, tz="UTC"
    ),

    catchup=False,

    tags=["sales", "etl", "data-engineering"]
)
def sales_etl_pipeline():

    @task
    def extract_api():

        df = extract_api_sales()

        print(f"API records extracted: {len(df)}")

        return len(df)

    @task
    def extract_csv():

        df = extract_csv_sales()

        print(f"CSV records extracted: {len(df)}")

        return len(df)

    @task
    def transform_data():

        df = transform_sales()

        print(f"Transformed records: {len(df)}")

        return len(df)

    @task
    def load_database():

        rows = load_sales()

        print(f"Database rows loaded: {rows}")

        return rows

    # Define execution order

    api_task = extract_api()

    csv_task = extract_csv()

    transform_task = transform_data()

    load_task = load_database()

    api_task >> csv_task >> transform_task >> load_task


sales_etl_pipeline()
