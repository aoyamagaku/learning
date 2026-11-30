-- select c.customer_id, first_name, last_name,
--        count(payment_id) as payment_count,
--        sum(amount) as total_amount
-- from customer as c
-- join payment as p on p.customer_id = c.customer_id
-- group by c.customer_id
-- HAVING SUM(amount) > (
--     SELECT AVG(total)
--     FROM (
--              SELECT SUM(amount) AS total
--              FROM payment
--              GROUP BY customer_id
--          ) AS t
-- )
-- order by total_amount desc;
--
-- select film_id, title, rental_rate
-- from film
-- where rental_rate > (select avg(rental_rate) from film)
-- ORDER BY rental_rate DESC;
--
-- select c.customer_id, first_name, last_name,
--        count(payment_id) as payment_count,
--        sum(amount) as total_amount
-- from customer as c
-- join payment as p on p.customer_id = c.customer_id
-- group by c.customer_id
-- having count(payment_id) > (select count(payment.payment_id)
--                             from payment
--                             where payment.customer_id = 1)
-- order by payment_count desc;

SELECT MAX(total) AS max_total_amount
FROM (
         SELECT SUM(amount) AS total
         FROM payment
         GROUP BY customer_id
     );