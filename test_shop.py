from shop import find_purchases

def test_find_purchases_returns_habr():
    purchases = [{"name": "хлеб", "quantity": 2, "price": 25}]
    result = find_purchases(purchases, "хлеб")
    assert len(result) == 1