FROM apache/airflow:3.4.1-python3.13

# dbt gets its own virtual environment so its dependencies cannot clash with Airflow's.
RUN python -m venv /home/airflow/dbt-venv \
    && /home/airflow/dbt-venv/bin/pip install --no-cache-dir dbt-core==1.12.8 dbt-postgres==1.11.0
