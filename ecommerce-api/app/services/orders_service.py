from fastapi import HTTPException
from app.database import get_db

# Funkcja czystej logiki wyciągnięta dla ułatwienia testów
def calculate_total_price(items: list, db_conn) -> float:
    total = 0.0
    for item in items:
        product = db_conn.execute("SELECT price, stock FROM products WHERE id = ?", (item.product_id,)).fetchone()
        if not product:
            raise HTTPException(status_code=404, detail=f"Produkt ID {item.product_id} nie istnieje.")
        if product["stock"] < item.quantity:
            raise HTTPException(status_code=400, detail=f"Brak wystarczającej ilości produktu ID {item.product_id}.")
        total += product["price"] * item.quantity
    return round(total, 2)

def create_order(user_id: int, data):
    with get_db() as db:
        total_price = calculate_total_price(data.items, db)
        
        cursor = db.cursor()
        cursor.execute("INSERT INTO orders (user_id, total_price, status) VALUES (?, ?, ?)", 
                       (user_id, total_price, "nowe"))
        db.commit()
        return {"order_id": cursor.lastrowid, "total_price": total_price, "status": "nowe", "message": "Zamówienie złożone."}

def get_user_orders(user_id: int):
    with get_db() as db:
        return [dict(row) for row in db.execute("SELECT * FROM orders WHERE user_id = ?", (user_id,)).fetchall()]