"""Load the sales CSV into Postgres, build and test the dbt models, refresh the dashboard data."""

import json
from pathlib import Path

from airflow.providers.postgres.hooks.postgres import PostgresHook
from airflow.sdk import dag, task

PROJECT = Path("/opt/project")
DBT = "/home/airflow/dbt-venv/bin/dbt"

RAW_COLUMNS = [
    "invoice_id", "branch", "city", "customer_type", "gender", "product_line", "unit_price", "quantity", "tax",
    "total", "date", "time", "payment", "cogs", "gross_margin_pct", "gross_income", "rating",
]

# Keys the dashboard's JavaScript expects, mapped to fct_sales columns.
DASHBOARD_FIELDS = {
    "id": "invoice_id", "branch": "branch", "city": "city", "ctype": "customer_type", "gender": "gender",
    "product": "product_line", "price": "unit_price::float", "qty": "quantity", "tax": "tax::float",
    "total": "total::float", "date": "sale_date::text", "time": "sale_time::text", "payment": "payment_method",
    "cogs": "cogs::float", "gross": "gross_income::float", "rating": "rating::float",
}


# The dataset is a fixed file, so the DAG is triggered by hand instead of on a schedule.
@dag(schedule=None, catchup=False, max_active_runs=1, tags=["walmart", "dbt"])
def walmart_sales():
    @task
    def load_raw():
        """Replace raw.sales with the CSV. Every column stays text; dbt does the typing."""
        columns = ", ".join(f"{name} text" for name in RAW_COLUMNS)
        with PostgresHook("warehouse").get_conn() as conn, conn.cursor() as cur:
            cur.execute("CREATE SCHEMA IF NOT EXISTS raw")
            cur.execute(f"CREATE TABLE IF NOT EXISTS raw.sales (row_num int GENERATED ALWAYS AS IDENTITY, {columns})")
            cur.execute("TRUNCATE raw.sales RESTART IDENTITY")
            with cur.copy(f"COPY raw.sales ({', '.join(RAW_COLUMNS)}) FROM STDIN WITH (FORMAT csv, HEADER)") as copy:
                copy.write((PROJECT / "WalmartSalesData.csv").read_bytes())
            print(f"Loaded {cur.rowcount} rows")

    @task.bash
    def dbt_staging():
        return f"{DBT} build --select staging"

    @task.bash
    def dbt_marts():
        return f"{DBT} build --select marts"

    @task
    def refresh_dashboard():
        """Write fct_sales into the dashboard's RAW constant."""
        rows = PostgresHook("warehouse").get_records(
            f"SELECT {', '.join(DASHBOARD_FIELDS.values())} FROM analytics.fct_sales ORDER BY row_num"
        )
        data = json.dumps([dict(zip(DASHBOARD_FIELDS, row)) for row in rows], separators=(",", ":"))

        page = PROJECT / "walmart_dashboard.html"
        lines = page.read_text(encoding="utf-8").split("\n")
        targets = [i for i, line in enumerate(lines) if line.startswith("const RAW = ")]
        if len(targets) != 1:
            raise ValueError(f"Expected one 'const RAW' line in the dashboard, found {len(targets)}")
        lines[targets[0]] = f"const RAW = {data};"
        page.write_text("\n".join(lines), encoding="utf-8")
        print(f"Wrote {len(rows)} rows to {page.name}")

    load_raw() >> dbt_staging() >> dbt_marts() >> refresh_dashboard()


walmart_sales()
