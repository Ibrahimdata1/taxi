from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import timedelta
import pendulum

with DAG(dag_id="taxi_pipeline",schedule="00 07 * * *",start_date=pendulum.datetime(2026,12,14,tz="Asia/Bangkok"),catchup=False) as dag:
    run_main = BashOperator(task_id="run_main",bash_command="cd /Users/ibrahim/de_bootCamp/taxi && uv run main.py")
    run_weather = BashOperator(task_id="run_weather",bash_command="cd /Users/ibrahim/de_bootCamp/taxi && uv run weather.py",
                               retries=2,retry_delay=timedelta(seconds=10))
    run_main >> run_weather