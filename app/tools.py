import os
import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

load_dotenv()

def get_merchant(merchant_id):
    """Look up one merchant by its ID."""
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        return conn.execute(
            "SELECT merchant_id, merchant FROM merchants WHERE merchant_id = %s",
            (merchant_id,),
        ).fetchone()
        
def get_transaction(trans_num):
    """ Look up transaction by its ID"""
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        return conn.execute(
            """
            SELECT t.trans_num, t.trans_date_trans_time , t.merchant_id, m.merchant, t.customer_id, t.amt, t.merch_lat, t.merch_long, t.category
            FROM transactions t 
            JOIN merchants m ON m.merchant_id = t.merchant_id
            WHERE t.trans_num = %s""", 
            (trans_num,),
        ).fetchone()

def get_customer_history(customer_id, before, limit=20):
    """Return a customer's most recent payments before a given time, newest first."""
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row) as conn:
        return conn.execute(
            """
            SELECT t.trans_num, t.trans_date_trans_time , t.merchant_id, m.merchant, t.customer_id, t.amt, t.category
            FROM transactions t
            JOIN merchants m ON m.merchant_id = t.merchant_id
            WHERE t.customer_id = %s AND t.trans_date_trans_time < %s
            ORDER BY t.trans_date_trans_time DESC
            LIMIT %s
            """, 
            (customer_id, before, limit),
        ).fetchall()
    
    
    
if __name__ == "__main__":
    # print(get_merchant(312))
    # print(get_transaction("8cabf98e58e2b29f7684362fea1f026c"))
    # print(get_transaction("made-up-id"))
    
    for payment in get_customer_history(650, "2020-06-21 23:40:26", 5):
        print(payment)