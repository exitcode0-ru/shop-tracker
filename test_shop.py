from shop import find_purchases

def test_find_purchases_exact_match():
    purchases = [{"name": "хлеб", "quantity": 2, "price": 25}]
    result = find_purchases(purchases, "хлеб")
    assert len(result) == 1

def test_find_purchases_case_insensitive():
    purchases = [{"name": "Хлеб", "quantity": 2, "price": 25}]
    result = find_purchases(purchases, "хлеб")
    assert len(result) == 1

def test_find_purchases_substring():
    purchases = [{"name": "хлеб белый", "quantity": 2, "price": 25}]
    result = find_purchases(purchases, "хлеб")
    assert len(result) == 1

def test_find_purchases_no_matches():
    purchases = [{"name": "хлеб", "quantity": 2, "price": 25}]
    result = find_purchases(purchases, "молоко")
    assert len(result) == 0

def test_find_purchases_multiple_matches():
    purchases = [
        {"name": "хлеб", "quantity": 2, "price": 25},
        {"name": "хлеб белый", "quantity": 1, "price": 40}
    ]
    result = find_purchases(purchases, "хлеб")
    assert len(result) == 2

def test_find_purchases_empty_search():
    purchases = [{"name": "хлеб", "quantity": 2, "price": 25}]
    result = find_purchases(purchases, "")
    assert len(result) == 1