-- Q0 (fact): How many different categories did customer 45 use
-- before 2020-06-21 12:14:00?
SELECT COUNT(DISTINCT category)
FROM transactions
WHERE customer_id = 45
  AND trans_date_trans_time < '2020-06-21 12:14:00';


-- Q1 (fact): What was customer 40's average payment
-- before 2020-06-21 12:14:00, to 2 decimal places?

SELECT ROUND(AVG(amt),2)
FROM transactions
WHERE customer_id = 40 AND trans_date_trans_time < '2020-06-21 12:14:00';
