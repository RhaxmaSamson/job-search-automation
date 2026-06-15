from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List

router = APIRouter()

class User(BaseModel):
    username: str
    password: str

class UserInDB(User):
    hashed_password: str

fake_users_db = {}

@router.post("/register", response_model=User)
async def register(user: User):
    if user.username in fake_users_db:
        raise HTTPException(status_code=400, detail="Username already registered")
    fake_users_db[user.username] = user.password  # In a real app, hash the password
    return user

@router.post("/login")
async def login(user: User):
    if user.username not in fake_users_db or fake_users_db[user.username] != user.password:
        raise HTTPException(status_code=400, detail="Invalid username or password")
    return {"message": "Login successful"}