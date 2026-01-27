from datetime import datetime
import json

from airflow import DAG
from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.operators.python import PythonOperator

CONN_ID = "llmdp_postgres"


def insert_row(**context):
    hook = PostgresHook(postgres_conn_id=CONN_ID)
    sql = (
        """
        INSERT INTO llm_job_hist (job_type, job_endpoint, params, created_time)
        VALUES (%s, %s, %s::json, %s)
        """
    )

    params = context.get("params", {})
    job_type = params.get("job_type", "test")
    job_endpoint = params.get("job_endpoint", "http://localhost")
    payload = params.get("payload", {"a": 1})
    created_time = datetime.now()

    hook.run(sql, parameters=(job_type, job_endpoint, json.dumps(payload), created_time))


with DAG(
    dag_id="insert_llm_job_hist",
    start_date=datetime(2025, 1, 1),
    schedule=None,
    catchup=False,
    default_args={"owner": "airflow"},
    tags=["llmdp"],
):
    insert_task = PythonOperator(
        task_id="insert_llm_job_hist_row",
        python_callable=insert_row,
        params={
            "job_type": "inference",
            "job_endpoint": "https://api.example.com/infer",
            "payload": {"prompt": "hello"},
        },
    )

dag = insert_task.dag

if __name__ == "__main__":
    dag.test()