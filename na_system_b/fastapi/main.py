
from fastapi import FastAPI

app = FastAPI(
    title="NA System API",
    description="My first FastAPI project",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to NA System",
        "status": "Running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
