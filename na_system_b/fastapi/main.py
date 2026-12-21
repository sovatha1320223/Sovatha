
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from contextlib import asynccontextmanager

import db


@asynccontextmanager
async def lifespan(app: FastAPI):
    await db.create_table()
    yield


app = FastAPI(
    title="User Management API",
    description="FastAPI and PostgreSQL CRUD Project",
    version="1.0.0",
    lifespan=lifespan
)


class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    age: int = Field(ge=1, le=120)


@app.get("/")
async def home():
    return {"message": "User Management API is running"}


@app.post("/users", status_code=201)
async def create_user(user: UserCreate):
    result = await db.create_user(user.name, user.age)
    return {
        "message": "User created successfully",
        "data": dict(result)
    }


@app.get("/users")
async def get_users():
    users = await db.read_users()
    return [dict(user) for user in users]


@app.get("/users/{user_id}")
async def get_user(user_id: int):
    user = await db.read_user(user_id)

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    return dict(user)


@app.put("/users/{user_id}")
async def update_user(user_id: int, user: UserCreate):
    result = await db.update_user(
        user_id,
        user.name,
        user.age
    )

    if result is None:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "message": "User updated successfully",
        "data": dict(result)
    }


@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    result = await db.delete_user(user_id)

    if result is None:
        raise HTTPException(status_code=404, detail="User not found")

    return {
        "message": "User deleted successfully",
        "id": result["id"]
    }
