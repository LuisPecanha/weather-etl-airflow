from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

from utils.config_loader import load_config
from etl.extraction import extract
from etl.transformation import transform
from etl.loaders import load_to_csv, load_to_sqlite

import os

default_args = {
    "owner": "airflow",
    "retries": 2,
    "retry_delay": timedelta(seconds=10),
}

weather_config = load_config("openweather.yaml")
API_KEY = weather_config["API_KEY"]
CITY = "Curitiba"

CSV_PATH = os.path.abspath("./data/weather_data.csv")
DB_PATH = os.path.abspath("./db/weather.db")

with DAG(
    dag_id="daily_weather_etl",
    default_args=default_args,
    description="Weather ETL to CSV and SQLite every 10 minutes",
    schedule_interval="* * * * *",
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=["weather", "etl"],
) as dag:

    extract_task = PythonOperator(
        task_id="extract",
        python_callable=extract,
        op_kwargs={
            "city" : CITY,
            "api_key" : API_KEY
        }
    )
    transform_task = PythonOperator(
        task_id="transform",
        python_callable=transform
    )
    load_csv_task = PythonOperator(
        task_id="load_to_csv",
        python_callable=load_to_csv,
        op_kwargs={
            "csv_path" : CSV_PATH
        }
    )
    load_sqlite_task = PythonOperator(
        task_id="load_to_sqlite",
        python_callable=load_to_sqlite,
        op_kwargs={
            "db_path" : DB_PATH
        }
    )

    extract_task >> transform_task >> [load_csv_task, load_sqlite_task]