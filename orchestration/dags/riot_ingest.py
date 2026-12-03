from datetime import datetime
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="riot_ingest",
    schedule="@daily",
    start_date=datetime(2026, 12, 1),
    catchup=False,
) as dag:
    BashOperator(
        task_id="run_dlt_pipeline",
        bash_command=(
            "cd ~/learning/lol-tilt/ingestion && uv run src/lol_tilt_ingestion/pipeline.py"
        ),
        env={"AWS_PROFILE": "daniel"},
        append_env=True,
    )