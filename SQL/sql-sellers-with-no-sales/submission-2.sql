-- Write your query below
select seller_name from seller where seller_id NOT IN (select seller_id from orders where EXTRACT(YEAR from sale_date) = '2020') ORDER BY seller_name;