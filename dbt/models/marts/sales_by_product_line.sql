select
    product_line,
    count(*) as transactions,
    sum(total) as revenue,
    round(avg(rating), 2) as avg_rating
from {{ ref('fct_sales') }}
group by product_line
