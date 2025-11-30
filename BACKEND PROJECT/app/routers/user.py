from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

# Pydantic schema
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

# Dummy in-memory storage
fake_users_db = []

@router.post("/")
def create_user(user: UserCreate):
    fake_users_db.append(user)
    return {"message": "User created successfully", "user": user}

@router.get("/")
def get_users():
    return fake_users_db
