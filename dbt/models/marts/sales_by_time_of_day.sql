select
    time_of_day,
    count(*) as transactions,
    sum(total) as revenue,
    round(avg(rating), 2) as avg_rating
from {{ ref('fct_sales') }}
group by time_of_day
