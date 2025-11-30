from fastapi import FastAPI
from app.routers import items, user  # or users

app = FastAPI()

app.include_router(items.router)
app.include_router(user.router)  # or users.router

@app.get("/")
def read_root():
    return {"message": "API is running!"}
