from fastapi import APIRouter, Depends
from app.models.schemas import OrderCreate
from app.controllers import orders_controller
from app.middleware.auth_middleware import get_current_user

router = APIRouter(prefix="/orders", tags=["Zamówienia"])

@router.post("/", status_code=201)
def create(data: OrderCreate, user_id: int = Depends(get_current_user)):
    return orders_controller.create(user_id, data)

@router.get("/")
def get_my_orders(user_id: int = Depends(get_current_user)):
    return orders_controller.get_my_orders(user_id)