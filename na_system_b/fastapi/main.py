
from fastapi import FastAPI
from pydantic import BaseModel
from contextlib import asynccontextmanager

import db


@asynccontextmanager
async def lifespan(app: FastAPI):
    await db.create_table()
    yield


app = FastAPI(lifespan=lifespan)


class User(BaseModel):
    name: str
    age: int


@app.get("/")
def read_root():
    return {"message": "FastAPI is working!"}


@app.post("/users")
async def create_user(user: User):
    result = await db.create_user(user.name, user.age)

    return {
        "message": "User saved successfully",
        "user": dict(result)
    }


@app.get("/users")
async def get_users():
    result = await db.read_user()
    return [dict(user) for user in result]
