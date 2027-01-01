-- Q1 (fact): How many different categories did customer 45 use
-- before 2020-06-21 12:14:00?
SELECT COUNT(DISTINCT category)
FROM transactions
WHERE customer_id = 45
  AND trans_date_trans_time < '2020-06-21 12:14:00';


-- Q2 (fact): What was customer 40's average payment
-- before 2020-06-21 12:14:00, to 2 decimal places?

SELECT ROUND(AVG(amt),2)
FROM transactions
WHERE customer_id = 40 AND trans_date_trans_time < '2020-06-21 12:14:00';
-- Answer : 56.43


-- Q3: how many payments did customer 40 make 
-- before '2020-06-21 12:14:00' ?
SELECT COUNT(*)
FROM transactions
WHERE customer_id = 40 AND trans_date_trans_time < '2020-06-21 12:14:00';
-- Answer 2552

-- Q4: What is customer 40's largest payment and the merchant 
-- before '2020-06-21 12:14:00' ?
SELECT merchant, t.amt
FROM transactions t 
JOIN merchants m ON t.merchant_id = m.merchant_id
WHERE t.customer_id = 40 AND t.trans_date_trans_time < '2020-06-21 12:14:00'
ORDER BY t.amt DESC
LIMIT 1;
-- Answer :  Kihn Inc , 3373.11 


-- Q5: How many transactions did customer 605 make the 24 hours before 
-- before transaction 8cabf98e58e2b29f7684362fea1f026c?
SELECT COUNT(*)
FROM transactions
WHERE trans_num = 8cabf98e58e2b29f7684362fea1f026c AND trans_date_trans_time > '2020-06-20 23:40:26' AND trans_date_trans_time =< '2020-06-20 23:40:26'