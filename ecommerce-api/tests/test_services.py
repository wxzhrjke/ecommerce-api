import pytest
import sqlite3
from app.services.orders_service import calculate_total_price
from app.models.schemas import OrderItemCreate

def test_calculate_total_price():
    # Tworzymy bazę testową w pamięci
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, price REAL, stock INTEGER)")
    conn.execute("INSERT INTO products (id, price, stock) VALUES (1, 100.0, 10), (2, 50.0, 5)")
    
    items = [OrderItemCreate(product_id=1, quantity=2), OrderItemCreate(product_id=2, quantity=1)]
    
    # Testujemy czystą logikę biznesową - poprawne zliczanie kwoty koszyka
    total = calculate_total_price(items, conn)
    assert total == 250.0  # (2 * 100) + (1 * 50)