from fastapi import HTTPException
from passlib.context import CryptContext
import jwt
from datetime import datetime, timedelta
import os
from app.database import get_db
from dotenv import load_dotenv
load_dotenv()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
JWT_SECRET = os.getenv("JWT_SECRET")

def register_user(email: str, password: str) -> dict:
    with get_db() as db:
        cursor = db.cursor()
        cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
        if cursor.fetchone():
            raise HTTPException(status_code=409, detail="Użytkownik z tym emailem już istnieje.")
        
        hashed_password = pwd_context.hash(password)
        cursor.execute("INSERT INTO users (email, password) VALUES (?, ?)", (email, hashed_password))
        db.commit()
        return {"message": "Rejestracja udana", "id": cursor.lastrowid, "email": email}

def login_user(email: str, password: str) -> dict:
    with get_db() as db:
        cursor = db.cursor()
        cursor.execute("SELECT id, password FROM users WHERE email = ?", (email,))
        user = cursor.fetchone()
        
        if not user or not pwd_context.verify(password, user["password"]):
            raise HTTPException(status_code=401, detail="Nieprawidłowy email lub hasło.")
        
        expire = datetime.utcnow() + timedelta(hours=24)
        token = jwt.encode({"user_id": user["id"], "exp": expire}, JWT_SECRET, algorithm=os.getenv("JWT_ALGORITHM"))
        return {"token": token, "token_type": "bearer"}