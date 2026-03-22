from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator


def greet(**context):
    print("Hello from Airflow 3 sample DAG!")


def add(a, b, **context):
    result = a + b
    print(f"Sum: {result}")


with DAG(
    dag_id="sample_dag",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
    default_args={
        "owner": "airflow",
        "retries": 1,
        "retry_delay": timedelta(minutes=1),
    },
    tags=["example"],
):

    t1 = PythonOperator(
        task_id="greets",
        python_callable=greet,
    )

    t2 = PythonOperator(
        task_id="add_numbers",
        python_callable=add,
        op_kwargs={"a": 1, "b": 2},
    )

    t1 >> t2
