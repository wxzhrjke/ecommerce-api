from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from app.routers import auth, products, orders
from app.database import init_db

app = FastAPI(title="E-commerce API", version="1.0.0", description="Projekt zaliczeniowy z architekturą warstwową.")

# Inicjalizacja bazy
init_db()

# Globalna obsługa błędów (Wymóg na 5)
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content={"error": {"status": 500, "message": "Wewnętrzny błąd serwera."}})

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=422, content={"error": {"status": 422, "message": "Błąd walidacji danych.", "details": exc.errors()}})

app.include_router(auth.router)
app.include_router(products.router)
app.include_router(orders.router)

@app.get("/", tags=["Info"])
def root():
    return {"message": "E-commerce API działa!", "docs": "/docs"}