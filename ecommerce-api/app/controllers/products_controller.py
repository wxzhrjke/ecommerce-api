from app.services import products_service
def get_all(): return products_service.get_all_products()
def get_by_id(pid): return products_service.get_product_by_id(pid)
def create(data): return products_service.create_product(data)
def update(pid, data): return products_service.update_product(pid, data)
def delete(pid): return products_service.delete_product(pid)