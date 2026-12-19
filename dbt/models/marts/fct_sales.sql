select
    *,
    to_char(sale_date, 'FMMonth') as month_name,
    to_char(sale_date, 'FMDay') as day_name,
    case
        when sale_time < '12:00' then 'Morning'
        when sale_time < '17:00' then 'Afternoon'
        else 'Evening'
    end as time_of_day
from {{ ref('stg_sales') }}
