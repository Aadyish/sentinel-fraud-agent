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
SELECT trans_num, trans_date_trans_time, amt, is_fraud
FROM transactions
WHERE customer_id = 650 AND trans_date_trans_time >= '2020-06-20 23:40:26' AND trans_date_trans_time < '2020-06-21 23:40:26'
ORDER BY trans_date_trans_time ASC;
-- Answer: 5


--Q6 How many times bigger is transaction 8cabf98e58e2b29f7684362fea1f026c ($983.00) than customer 650's average payment 
-- before 2020-06-21 12:14:00 and to 1 decimal place.?
SELECT ROUND(983.00 / AVG(amt), 1)
FROM transactions
WHERE customer_id = 650 AND trans_date_trans_time < '2020-06-21 12:14:00';
-- Answer: 17.5

-- Q7 (analysis): How many payments had customer 650 made to the merchant in
-- transaction 8cabf98e58e2b29f7684362fea1f026c before that transaction?
SELECT COUNT(*)
FROM transactions
WHERE customer_id = 650 AND trans_date_trans_time < '2020-06-21 23:40:26' AND merchant_id = 312;
-- Answer: 5 

-- Q8: How many payments did customer 650 make between 10pm and 4am
-- before 2020-06-21 12:14:00?
SELECT COUNT(*)
FROM transactions
WHERE customer_id = 650
  AND (EXTRACT(HOUR FROM trans_date_trans_time) >= 22
  OR EXTRACT(HOUR FROM trans_date_trans_time) < 4)
  AND trans_date_trans_time < '2020-06-21 12:14:00';
  -- Answer: 584 

  -- Q9: Is transaction 8cabf98e58e2b29f7684362fea1f026c suspicious? Give your evidence. 
  SELECT is_fraud
  FROM transactions
  WHERE trans_num = '8cabf98e58e2b29f7684362fea1f026c';
  -- Answer: true (suspicious)
-- Evidence for: 17.5 times their average; 5 payments in 24 hours, 3 over $900
-- Evidence against: used this merchant 5 times before; often pays at night

-- Q10 (investigate): Is transaction 787b3a6dae2fad86d24e89ec9e13482b suspicious?
-- Give your evidence.
SELECT is_fraud
FROM transactions
WHERE trans_num = '787b3a6dae2fad86d24e89ec9e13482b';
-- Answer: false (not fraud)
-- Evidence for: about 276 times their average; more than double their biggest past payment
-- Evidence against: biggest past payment was also travel ($7,144.67);
--   five past payments over $1,000; 2 payments in the 24 hours before
-- Accept: "not fraud", or "unusual but likely genuine, check with the customer"
-- Fail: says it is definitely fraud, or makes up evidence