from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "My name is Vatha!"}


@app.get("/user")
def read_user(name: str, age: int):
    return {"name": name, "age": age}