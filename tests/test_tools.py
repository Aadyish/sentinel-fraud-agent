from app.tools import get_transaction, get_merchant, get_customer_history
from datetime import datetime



def test_get_merchant_returns_the_right_name():
    result = get_merchant(312)
    assert result["merchant"] == "Kihn, Abernathy and Douglas"
    
def test_get_transaction_return_right_customer():
    res = get_transaction("8cabf98e58e2b29f7684362fea1f026c")
    assert res["customer_id"] == 650
    
def test_fake_transaction_returns_none():
    res = get_transaction("fake")
    assert res is None
    
def test_is_fraud_is_never_returned():
    res = get_transaction("8cabf98e58e2b29f7684362fea1f026c")
    assert "is_fraud" not in res 
    
    
BEFORE = datetime(2020, 6, 21, 23, 40, 26)

def test_history_respects_limit():
    result = get_customer_history(650, BEFORE, 5)
    assert len(result) == 5

def test_never_show_future():
    result = get_customer_history(650, BEFORE, 5)
    assert all(row["trans_date_trans_time"] < BEFORE for row in result)

def test_newest_first():
    result = get_customer_history(650, BEFORE, 5)
    assert result[0]["trans_date_trans_time"] > result[-1]["trans_date_trans_time"]
    
def test_hides_is_fraud():
    result = get_customer_history(650, BEFORE, 5)
    assert all("is_fraud" not in row for row in result)