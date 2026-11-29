
from fastapi import FastAPI

app = FastAPI(title="ROS Cambodia Test Server")

@app.get("/")
def home():
    return {
        "server": "ROS Cambodia",
        "status": "online",
        "message": "Welcome to ROS Cambodia!"
    }

@app.get("/health")
def health():
    return {"status": "ok"}
