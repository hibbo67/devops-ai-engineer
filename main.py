import os
import redis
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/redis")
def redis_check():
    r = redis.Redis(host=os.getenv("REDIS_HOST", "localhost"), port=6379, socket_connect_timeout=2)
    return {"redis": r.ping()}

@app.get("/config")
def config():
    return {
        "app_name": os.getenv("APP_NAME", "unknown"),
        "environment": os.getenv("ENVIRONMENT", "unknown"),
        "secret_loaded": bool(os.getenv("API_KEY")),
    }
