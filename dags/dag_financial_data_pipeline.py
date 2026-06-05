from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

# Importation des modules de production 
from include.financial_data_pipeline.extract import extract_data_callable
from include.financial_data_pipeline.transform import transform_data_callable
from include.financial_data_pipeline.load import load_data_callable

# DAG

with DAG (
    dag_id= "financial_data_pipeline",
    start_date = datetime(2026, 1, 1),
    schedule =None,
    catchup=False,
    max_active_runs=1,
    render_template_as_native_obj=True
) as dag :
    
    extract_data = PythonOperator(
        dag=dag,
        task_id="extract_data",
        python_callable=extract_data_callable
    )

    transform_data = PythonOperator(
        dag=dag,
        task_id='transform_data',
        python_callable=transform_data_callable,
        op_kwargs={'data_json':"{{ ti.xcom_pull(task_ids='extract_data') }}"}
    )

    load_data = PythonOperator(
        dag=dag,
        task_id='load_data',
        python_callable=load_data_callable,
        op_kwargs={'clean_data': "{{ ti.xcom_pull(task_ids='transform_data') }}"}
    )

# Dépendances entre les tâches
extract_data >> transform_data >> load_data


