************ Airflow DAG flow **************

from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

def extract_sales_data():
    # Simulate extracting data from POS, Web, and Mobile sources
    print("Extracting sales data from POS, Web, and Mobile sources...")
    # Example: return data as dictionary
    return {"POS": 1000, "Web": 1500, "Mobile": 1200}

def transform_sales_data(ti):
    # Retrieve extracted data from previous task
    raw_data = ti.xcom_pull(task_ids='extract_sales_data')
    print(f"Raw data received: {raw_data}")
    
    # Simulate data cleaning and enrichment
    transformed_data = {k: v * 1.1 for k, v in raw_data.items()}  # Apply 10% uplift
    print(f"Transformed data: {transformed_data}")
    
    # Push transformed data to next task
    ti.xcom_push(key='transformed_data', value=transformed_data)

def load_to_warehouse(ti):
    # Retrieve transformed data
    data = ti.xcom_pull(task_ids='transform_sales_data', key='transformed_data')
    print(f"Loading data to warehouse: {data}")
    # Simulate loading to data warehouse
    # Example: write to database or cloud storage
    print("Data successfully loaded to warehouse.")

with DAG(
    dag_id="retail_etl_pipeline",
    start_date=datetime(2023, 1, 1),
    schedule_interval="@daily",
    catchup=False
) as dag:

    extract = PythonOperator(
        task_id="extract_sales_data",
        python_callable=extract_sales_data
    )

    transform = PythonOperator(
        task_id="transform_sales_data",
        python_callable=transform_sales_data
    )

    load = PythonOperator(
        task_id="load_to_warehouse",
        python_callable=load_to_warehouse
    )

    # Define task dependencies
    extract >> transform >> load
