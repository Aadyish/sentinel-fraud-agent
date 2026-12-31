CREATE TABLE customers(
    customer_id INTEGER PRIMARY KEY,
    city TEXT NOT NULL,
    state TEXT NOT NULL,
    zip TEXT NOT NULL, 
    lat FLOAT NOT NULL, 
    long FLOAT NOT NULL,  
    city_pop INTEGER NOT NULL 
);

CREATE TABLE merchants (
    merchant_id INTEGER PRIMARY KEY,
    merchant TEXT NOT NULL UNIQUE
);


CREATE TABLE transactions (
    trans_num TEXT PRIMARY KEY,
    trans_date_trans_time TIMESTAMP NOT NULL, 
    merchant_id INTEGER NOT NULL REFERENCES merchants (merchant_id),
    customer_id INTEGER NOT NULL REFERENCES customers (customer_id),
    amt NUMERIC (10,2) NOT NULL, 
    merch_lat FLOAT NOT NULL, 
    merch_long FLOAT NOT NULL, 
    category TEXT NOT NULL,
    is_fraud BOOLEAN NOT NULL 
); 