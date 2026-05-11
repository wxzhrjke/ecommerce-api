from fastapi import APIRouter, Depends
from app.models.schemas import ProductCreate, ProductUpdate
from app.controllers import products_controller
from app.middleware.auth_middleware import get_current_user

router = APIRouter(prefix="/products", tags=["Produkty"])

@router.get("/")
def get_all(): return products_controller.get_all()

@router.get("/{product_id}")
def get_by_id(product_id: int): return products_controller.get_by_id(product_id)

@router.post("/", status_code=201)
def create(data: ProductCreate, user_id: int = Depends(get_current_user)):
    return products_controller.create(data)

@router.put("/{product_id}")
def update(product_id: int, data: ProductUpdate, user_id: int = Depends(get_current_user)):
    return products_controller.update(product_id, data)

@router.delete("/{product_id}")
def delete(product_id: int, user_id: int = Depends(get_current_user)):
    return products_controller.delete(product_id)