from app.services import orders_service
def create(user_id, data): return orders_service.create_order(user_id, data)
def get_my_orders(user_id): return orders_service.get_user_orders(user_id)