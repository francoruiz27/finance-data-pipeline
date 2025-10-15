from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
sys.path.append('/opt/airflow')

from scripts.fetch_assets import fetch_and_store_data

default_args = {
    'owner': 'airflow',
    'depends_on_past': False,
    'start_date': datetime(2025, 10, 15),
    'retries': 0,
    #'retry_delay': timedelta(minutes=5)
}

with DAG(
    dag_id='coingecko_ingest_dag',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
) as dag:

    fetch_and_store = PythonOperator(
        task_id='fetch_and_store',
        python_callable=fetch_and_store_data
    )

    fetch_and_store
