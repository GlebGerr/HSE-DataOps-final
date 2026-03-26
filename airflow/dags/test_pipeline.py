from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator


def print_message():
    print("Airflow pipeline for final DataOps homework is working")


with DAG(
    dag_id="final_dataops_test_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["final", "dataops"],
) as dag:

    task_hello = PythonOperator(
        task_id="print_message",
        python_callable=print_message,
    )