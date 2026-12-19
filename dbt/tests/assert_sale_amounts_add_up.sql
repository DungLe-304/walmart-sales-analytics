-- Fails for any invoice where price x quantity, the 5% tax, and the total disagree.
select invoice_id
from {{ ref('fct_sales') }}
where
    cogs != unit_price * quantity
    or tax != cogs * 0.05
    or total != cogs + tax
