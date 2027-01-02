from app.tools import get_transaction, get_merchant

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