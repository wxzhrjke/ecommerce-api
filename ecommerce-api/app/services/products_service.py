from fastapi import HTTPException
from app.database import get_db

def get_all_products():
    with get_db() as db:
        return [dict(row) for row in db.execute("SELECT * FROM products").fetchall()]

def get_product_by_id(product_id: int):
    with get_db() as db:
        product = db.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
        if not product:
            raise HTTPException(status_code=404, detail="Produkt nie został znaleziony.")
        return dict(product)

def create_product(data):
    with get_db() as db:
        cursor = db.cursor()
        cursor.execute("INSERT INTO products (name, price, category, stock) VALUES (?, ?, ?, ?)", 
                       (data.name, data.price, data.category, data.stock))
        db.commit()
        return {"id": cursor.lastrowid, "message": "Produkt został dodany."}

def delete_product(product_id: int):
    with get_db() as db:
        cursor = db.cursor()
        cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
        db.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Produkt nie istnieje.")
        return {"message": "Produkt został usunięty."}

def update_product(product_id: int, data):
    product = get_product_by_id(product_id)
    with get_db() as db:
        new_name = data.name if data.name else product["name"]
        new_price = data.price if data.price else product["price"]
        db.execute("UPDATE products SET name = ?, price = ? WHERE id = ?", (new_name, new_price, product_id))
        db.commit()
        return {"message": "Produkt zaktualizowany."}