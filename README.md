# 🛒 Supermarket Sales Analytics Dashboard

An end-to-end exploratory data analysis (EDA) project on sales transactions from three branches of a supermarket chain in Myanmar: Yangon, Mandalay, and Naypyitaw (Jan–Mar 2019). A dbt pipeline, orchestrated by Airflow and run in Docker, models and tests the data and feeds an interactive HTML dashboard.

🔗 **[Live Dashboard →](https://DungLe-304.github.io/walmart-sales-analytics/walmart_dashboard.html)**

---

## 📌 Project Overview

This project analyzes 1,000 sales transactions across three branches — Yangon, Mandalay, and Naypyitaw — to uncover revenue trends, customer behavior patterns, and product line performance.

**Key questions answered:**
- Which branch and product line generate the most revenue?
- What time of day and day of week drive the most sales?
- How do customer types (Member vs. Normal) and gender affect purchasing behavior?
- Which payment method is most commonly used?
- What is the average customer satisfaction rating across categories?

---

## 📊 Interactive Dashboard

The dashboard (`walmart_dashboard.html`) is a fully self-contained, browser-ready file featuring:

- **5 KPI cards** — Total Revenue, Transactions, Avg Order Value, Avg Rating, Gross Income
- **7 interactive charts** — Monthly revenue by branch, product line revenue, day-of-week trends, payment distribution, time-of-day analysis, gender breakdown, and branch comparison
- **Filter controls** — Slice data by Branch, Product Line, Customer Type, Gender, and Payment Method
- **Sortable summary table** — Product line performance with Good/Bad performance badges

No server or dependencies required — just open the `.html` file in any browser.

---

## ⚙️ Data Pipeline

```
WalmartSalesData.csv → raw.sales → stg_sales → fct_sales → walmart_dashboard.html
                       (Postgres)   (dbt)       (dbt)  └──→ 4 summary tables
```

The Airflow DAG `walmart_sales` runs four tasks in order:

1. **`load_raw`** replaces `raw.sales` with the CSV, so a rerun gives the same result.
2. **`dbt_staging`** casts types and checks keys, missing values and allowed categories.
3. **`dbt_marts`** builds `fct_sales` and summaries by branch, product line, day and time of day.
4. **`refresh_dashboard`** writes `fct_sales` into the dashboard's data.

If a dbt test fails, the run stops before the dashboard changes. There are 21 data tests, including one that price × quantity, tax and total agree on every invoice, and a unit test for the time-of-day cut-offs.

**Time of day** is defined once, in `fct_sales`: Morning before 12:00, Afternoon 12:00–16:59, Evening from 17:00.

---

## 🔍 Key Findings

| Insight | Finding |
|---|---|
| 💰 Top revenue branch | Naypyitaw (Branch C) — **$110,568** |
| 🏆 Best product line | Food and Beverages — **$56,145** |
| 🕐 Peak sales time | **Afternoon** (454 transactions, $148K revenue) |
| 📅 Busiest day | **Saturday** (164 transactions) |
| ⭐ Highest-rated category | Food and Beverages — **7.11 / 10** |
| 💳 Most used payment | Ewallet & Cash — nearly tied (~34% each) |
| 👥 Customer split | Members vs. Normal — almost equal (501 vs. 499) |
| 📈 Gross margin | Consistent **4.76%** across all product lines |

---

## 🗂️ Project Structure

```
walmart-sales-analytics/
│
├── docker-compose.yml         # Postgres and Airflow
├── airflow/                   # Airflow image (with dbt) and the DAG
├── dbt/                       # Staging and mart models, tests
├── postgres/init.sql          # Creates Airflow's metadata database
├── WalmartSalesData.csv       # Raw dataset (1,000 rows)
├── walmart_dashboard.html     # Interactive analytics dashboard
└── README.md
```

---

## 🛠️ Tech Stack

| Tool | Usage |
|---|---|
| **dbt** | Data modeling and tests |
| **Airflow** | Pipeline orchestration |
| **Docker Compose** | Local environment |
| **PostgreSQL** | Warehouse |
| **HTML / CSS / JavaScript** | Interactive dashboard (no frameworks) |
| **Chart.js** | Data visualization (7 chart types) |

---

## 🚀 How to Use

**View the dashboard locally:**
1. Clone this repository
2. Open `walmart_dashboard.html` in any web browser
3. Use the filter dropdowns to explore the data

**Run the pipeline** (needs Docker, about 4 GB of disk):
1. Run `docker compose up --build`. On Linux, put `AIRFLOW_UID=$(id -u)` before it.
2. Open <http://localhost:8080>, turn on the `walmart_sales` DAG and trigger it.
3. Query the results: `docker compose exec postgres psql -U walmart -c "select * from analytics.sales_by_branch"`
4. Stop it with `docker compose down`. Add `-v` to delete the data too.

The setup is for local use only: the Airflow page has no login and the passwords are placeholders.

---

## 📁 Dataset

- **Source:** Supermarket Sales, available as a [public copy on Kaggle](https://www.kaggle.com/datasets/faresashraf1001/supermarket-sales). The original upload (`aungpyaeap/supermarket-sales`) is no longer public.
- **About the name:** the tutorial this project started from labels the data as Walmart's. It is not Walmart data. The repository and file names keep "walmart" so existing links still work.
- **Period:** January 2019 – March 2019
- **Records:** 1,000 transactions
- **Branches:** Branch A (Yangon), Branch B (Mandalay), Branch C (Naypyitaw)
- **Features:** Invoice ID, Branch, City, Customer Type, Gender, Product Line, Unit Price, Quantity, Tax, Total, Date, Time, Payment Method, COGS, Gross Income, Rating

---

## 🙏 Acknowledgements

This project started from [Princekrampah's WalmartSalesAnalysis](https://github.com/Princekrampah/WalmartSalesAnalysis) tutorial, which provided the CSV file, the analysis questions and the first SQL queries. The dashboard and the dbt, Airflow and Docker pipeline were added here.

---

## 👤 Author

**Tony Le**
Sophomore — Data Science, Truman State University
Seeking internships in Data Analytics, Data Engineering, and Data Science.

[![GitHub](https://img.shields.io/badge/GitHub-Profile-black?logo=github)](https://github.com/DungLe-304)
