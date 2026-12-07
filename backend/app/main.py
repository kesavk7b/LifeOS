from fastapi import FastAPI

app = FastAPI(
    title="LifeOS API",
    description="Your Personal AI Life Assistant",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to LifeOS",
        "status": "running"
    }


@app.get("/api/health")
def health():
    return {
        "status": "healthy"
    }