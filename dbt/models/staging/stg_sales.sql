select
    row_num,
    invoice_id,
    branch,
    city,
    customer_type,
    gender,
    product_line,
    unit_price::numeric(10, 2) as unit_price,
    quantity::int as quantity,
    tax::numeric(12, 4) as tax,
    total::numeric(12, 4) as total,
    date::date as sale_date,
    time::time as sale_time,
    payment as payment_method,
    cogs::numeric(10, 2) as cogs,
    gross_income::numeric(12, 4) as gross_income,
    rating::numeric(3, 1) as rating
from {{ source('raw', 'sales') }}
